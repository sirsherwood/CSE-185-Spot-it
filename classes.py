# CSE 185 Project: Spot-it
# Named sets

# Tier 1 and 2
BASIC_CLASSES = ["lightbulb", "anchor", "apple", "cheese", "spiderweb", "spider", "tree",
    "babybottle", "snowman", "lips", "candle", "cactus", "lock", "carrot", "knight", "cat", "dog", "scissors", "key", "trebleclef", "clock", 
    "clown", "ladybug", "heart", "pencil", "dolphin", "dinosaur", "hand", "dragon", "lightning", "bird", "exclamationpoint", "eye", 
    "fire", "flower", "fourleafclover", "ghost", "greensplats", "hammer", "icecube", "igloo", "leaf", "moon", "skull", "snowflake", "sun", 
    "sunglasses", "car", "tortoise", "stopsign", "water", "zebra", "questionmark", "compassrose", "basketball", "gingerbreadman", "cap"]

# Tier 3: National Parks
NATIONAL_PARKS_CLASSES = ["hikingboots", "mountainlion", "chokecherry", "lynx", "snowyegret", "campfire", "bearprint", "coyoteprint", "prairiedog",
    "alligator", "pricklypear", "backpack", "grizzlybear", "oakleafandacorn", "columbine", "carabiner", "bluebonnet", "waterbottle", 
    "lantern", "elk", "orchid", "firefly", "treefrog", "quail", "pelican", "joshuatreeleafandflower", "grayfox", "pitcherplant", 
    "sunflower", "bison", "poppy", "monkeyflower", "bat", "sequoialeafandcone", "deerprint", "badger", "rabbitprint", "bumblebee", 
    "skunk", "rattlesnake", "compass", "hornedlizard", "bighornsheep", "kangaroorat", "aspenleafandflower", "tent", "sleepingbag", 
    "red-tailedhawk", "pawpaw",  "tortoise", "otter", "sycamoreleafandflower", "binoculars", "plumerialeafandflower", "birdprint", 
    "forget-me-nots", "owl"]

# Tier 4: 49ers
FOOTBALL_CLASSES = ["football", "50yardline", "nflshield", "stadium", "whistle", "referee", "penaltyflag", "scoreboard", "goalpost", 
    "yardagemarker", "playboard", "touchdown", "sack", "hike", "americanflag", "watercooler", "snackvendor", "headphones", "lockers", 
    "nfclogo", "tickets", "sanfrancisco49erslogo", "sanfrancisco49erswordmark", "helmet", "homejersey", "roadjersey", "foreverfaithful", 
    "megaphone", "cheerleader", "number1fan", "foamfinger", "pennant", "mouthguard", "jacket", "shoulderpads", "gloves", "cleats", 
    "waterbottle", "quarterback", "runningback", "kicker", "tackle", "huddle", "california", "thecitybythebay", "stateflag", 
    "goldengatebridge", "hollywood", "lombardstreet", "rowhome", "palmtrees", "chinatown", "wharf", "sunshine", "californiaroll", 
    "grapes", "trolley"]




# Combine decks and remove dupes
ALL_CLASSES = sorted(set(BASIC_CLASSES + NATIONAL_PARKS_CLASSES + FOOTBALL_CLASSES))

# Mapping evaluation tier to class names
TIER_CLASSES = {
    1: BASIC_CLASSES,
    2: BASIC_CLASSES,
    3: NATIONAL_PARKS_CLASSES,
    4: FOOTBALL_CLASSES,
    "all" : ALL_CLASSES
}