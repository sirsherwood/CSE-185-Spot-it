# CSE 185 — Spot-It: Gemini Zero-Shot Implementation

## Purpose

This README documents Stephen's Gemini approach for the team report and reproduction of the final evaluation. Other team members' approaches should be documented separately.

## Objective

Identify the single shared icon between two Spot-It cards in a photograph. The mixed-domain evaluation includes Standard, National Parks, and 49ers decks, with variations in lighting, scale, orientation, perspective, background, and overlap. The deck is not supplied to the classifier.

## Methodology

The system uses Google's hosted `gemini-3.5-flash-lite` multimodal model for zero-shot classification. No custom training, fine-tuning, local model weights, or one-shot reference images are used. The model receives the original photograph and a prompt containing the combined, deduplicated official class vocabulary. The prompt describes the shared-symbol task, asks the model to account for geometric and lighting variations, and requires its best prediction as exactly one valid class name.

Image bytes and MIME type are passed through the Google Gen AI SDK. The returned text is stripped of surrounding whitespace, converted to lowercase, and checked against the official vocabulary. Invalid responses stop the batch rather than silently producing invalid labels. The system does not explicitly implement segmentation, homography, template matching, or feature extraction; visual recognition and matching are handled internally by Gemini.

```mermaid
flowchart TD
    A[Evaluation photograph] --> B[Image bytes and MIME type]
    B --> C[Gemini multimodal inference]
    P[Prompt and official class vocabulary] --> C
    C --> D[Normalize and validate class]
    D --> E[Append ID and Class to CSV]
    E --> F[Validate submission completeness]
    F --> G[Kaggle exact-match accuracy]
```

## Development history

Development used the photographs shared by classmates, not the official evaluation images. Early experiments explored supplying individual card photographs and combining them into a single image; one combined-image test returned the correct shared symbol, `sun`. The final approach processes the original two-card photograph directly. An explicit class vocabulary was adopted to enforce Kaggle's exact spellings. The development prompt allowed `no_match` because the shared photographs did not necessarily contain exactly two cards. The final prompt removes that option because official images are expected to have exactly one shared symbol. The official spelling `nfclogo` is used.

### Development batch results (previous run)

| Metric | Value |
|---|---:|
| Available photographs | 608 |
| Processed | 486 |
| Valid class predictions | 387 |
| `no_match` responses | 99 |
| Unprocessed | 122 |
| Completion | 79.93% |
| Valid prediction coverage among processed images | 79.63% |

These are previously recorded development statistics, not a new experiment. The run stopped due to API quota limitations. **Coverage is not accuracy:** the predictions were not comprehensively checked against ground truth. Do not report 79.63% as accuracy.

## Reproduction

Use `SpotIt_Final_Evaluation.ipynb` rather than the experimental `Project.ipynb`.

1. Install Python/Jupyter and the dependencies (`pip install google-genai python-dotenv`).
2. Create a local `.env` file containing `GEMINI_API_KEY=YOUR_KEY`. Never commit the key or include it in the report or submission archive.
3. Obtain the official evaluation archive from Kaggle. Extract it and set `image_dir` to the directory containing the evaluation photographs.
4. Run the notebook cells in order. The default configuration is:

```python
gemini_model = "gemini-3.5-flash-lite"
request_delay = 6
image_dir = Path("eval_data/images")
output_csv = Path("gemini_final_predictions.csv")
```

5. If an API error or invalid response interrupts processing, rerun the batch cell after resolving the issue. Completed predictions are saved and skipped on subsequent runs. Use a fresh CSV for a different dataset.
6. Run the validation cell and submit the complete CSV to Kaggle. Rename the CSV as required by the Gradescope handout.

The notebook processes JPG, JPEG, PNG, and WEBP files directly within the configured directory. It waits six seconds between successful requests and flushes each CSV row immediately. It checks the header, duplicate IDs, unexpected IDs, invalid classes, and missing predictions. The elapsed-time measurement is for the current batch invocation only; sum invocation times if reporting total runtime.

CSV format:

```csv
ID,Class
img_001.jpg,pencil
img_002.jpg,snowman
```

Example rows are illustrative, not actual evaluation predictions.

## Official evaluation results

Accuracy = number of exactly correct class predictions / total evaluation images.

| Metric | Result |
|---|---|
| Evaluation image count | Pending |
| Completed predictions | Pending |
| Kaggle accuracy | Pending |
| Total inference runtime | Pending |

Fill in actual results after the run. Completeness and valid class output do not establish correctness. Official evaluation images must be used only for inference, not design, training, or tuning.

## Strengths and limitations

- No custom training or dedicated local GPU is required.
- A unified vocabulary supports all three decks without a separate deck classifier.
- Incremental CSV output allows recovery from interrupted runs.
- API availability, network connectivity, quotas, and response latency limit throughput. Quota interruptions were observed during development.
- Similar symbols, occlusion, small icons, poor lighting, and unfamiliar deck imagery are potential failure modes, not established measured trends.
- The model's internal decision process is not directly accessible. Explicit invariance to rotation, scale, or perspective is not guaranteed by the prompt.
- National Parks reference images are not used by this approach; it remains zero-shot across all decks.

## Team report handoff

The report is at most four pages and worth 50 points. Explain each implemented approach sufficiently for a TA to reproduce it, use appropriate course terminology, cite external ideas and models, discuss successes and shortcomings, and include useful figures and tables. Compare methods using actual results, not unverified predictions. Include the required link to the code archive with training data and model weights if used. For this hosted Gemini approach there are no custom weights or training data. Keep credentials out of the archive.

The pipeline diagram and development statistics above can be adapted into the report. Add the final Kaggle score and the other team members' methods/results before finalizing.

## References

- [Spot It 2026 competition](https://www.kaggle.com/competitions/spot-it-185-2026/overview)
- [Google Gemini API documentation](https://ai.google.dev/gemini-api/docs)
- [Gemini image understanding documentation](https://ai.google.dev/gemini-api/docs/image-understanding)
- [Project repository](https://github.com/sirsherwood/CSE-185-Spot-it)
