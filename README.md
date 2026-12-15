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

The development run stopped due to API quota limitations. The 79.63% figure measures the share of processed development images that received a valid class label. Those predictions were only partially checked against ground truth. The official Kaggle accuracy below measures exact matches against evaluation ground truth.

## Reproduction

Use `SpotIt_Final_Evaluation.ipynb` from the submission folder and keep that folder as the notebook's working directory.

1. Use Python 3.12 and run `python -m pip install -r requirements.txt` from the submission folder. Launch Jupyter with `python -m notebook` and open the final notebook with the Python environment where you installed the dependencies. The notebook also includes a `%pip` setup cell for the API dependencies.
2. Copy `.env.example` to `.env` in the submission folder and fill in `GEMINI_API_KEY` with the separately supplied key. Keep `.env` out of version control and submission archives.
3. Extract the separately supplied official evaluation images so the 206 photographs are directly inside `eval_data/images`, or set `image_dir` to their actual directory. The notebook scans that directory without recursing.
4. Run the cells in order. The setup cell uses these defaults.

```python
gemini_model = "gemini-3.5-flash-lite"
request_delay = 6
image_dir = Path("eval_data/images")
output_csv = Path("gemini_final_predictions.csv")
```

5. To reproduce inference from scratch, set `output_csv` in the setup cell to a new path such as `Path("gemini_reproduced_predictions.csv")` before running the batch. With the packaged CSV at the default path, the batch loads and skips all 206 existing predictions. If an API error or invalid response interrupts a fresh run, resolve the issue and rerun the batch cell with the same output path to resume. Use a fresh CSV for a different dataset.
6. Run the final validation cell and check that it reports 206 completed predictions and zero missing. Kaggle has already scored the packaged CSV. Follow the Gradescope handout for the required filename.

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
| Evaluation images | 206 |
| Completed predictions | 206 |
| Correct predictions | 181 |
| Incorrect predictions | 25 |
| Official Kaggle public accuracy | 87.864% |

Kaggle scored the submitted predictions using exact class matches. Official evaluation images were used only for inference.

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

The pipeline diagram, development coverage statistics, and official Kaggle result above can be adapted into the report. Include the other team members' methods and results before finalizing.

## References

- [Spot It 2026 competition](https://www.kaggle.com/competitions/spot-it-185-2026/overview)
- [Google Gemini API documentation](https://ai.google.dev/gemini-api/docs)
- [Gemini image understanding documentation](https://ai.google.dev/gemini-api/docs/image-understanding)
- [Project repository](https://github.com/sirsherwood/CSE-185-Spot-it)
