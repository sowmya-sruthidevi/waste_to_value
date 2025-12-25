from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# -------------------------------------------------
# 🔹 IMPORT DATASETS
# -------------------------------------------------
from farmer_dataset import farmer_dataset as farmerDataset
from household_dataset import household_dataset as householdDataset


# -------------------------------------------------
# 🔹 RELATED KEYWORDS (MERGED – FULL COVERAGE)
# -------------------------------------------------
RELATED_KEYWORDS = {

    # 🌾 Rice / Rice Straw (Farmer)
    "rice": [
        "rice", "paddy", "rice straw", "rice waste", "paddy straw",
        "వరి", "బియ్యం", "వరి గడ్డి", "వరి వ్యర్థం", "బియ్యం గడ్డి",
        "धान", "चावल", "धान का भूसा", "धान की पराली"
    ],

    # 🐄 Cow Dung (Farmer)
    "cow": [
        "cow", "cow dung", "dung", "manure",
        "ఆవు", "ఆవు పేడ", "పేడ",
        "गोबर"
    ],

    # 🐔 Poultry Litter (Farmer)
    "poultry": [
        "poultry", "poultry litter", "poultry waste",
        "కోళ్లు", "కోళ్ల పేడ", "కోడి పేడ",
        "मुर्गी", "मुर्गी खाद", "पोल्ट्री कचरा"
    ],

    # 🐟 Fish Pond Sludge (Farmer)
    "fish": [
        "fish", "fish pond", "pond", "pond sludge",
        "fish pond sludge", "fish pond waste",
        "చేప", "చెరువు", "మట్టి",
        "చెరువు మట్టి", "చేపల చెరువు మట్టి", "చేపల మట్టి",
        "मछली", "तालाब", "तालाब की गाद"
    ],

    # 🥬 Vegetable Peels (Household)
    "vegetable": [
        "vegetable", "vegetable waste", "vegetable peels",
        "కూరగాయ", "కూరగాయల తొక్కలు", "కూరగాయ వ్యర్థాలు",
        "सब्ज़ी", "सब्ज़ी के छिलके", "सब्ज़ी कचरा"
    ],

    # 🍎 Fruit Peels (Household)
    "fruit": [
        "fruit", "fruit waste", "fruit peels",
        "పండు", "పండ్ల తొక్కలు", "పండ్ల వ్యర్థాలు",
        "फल", "फलों के छिलके", "फल कचरा"
    ],

    # 🥚 Egg Shells (Household)
    "egg": [
        "egg", "egg shell", "egg shells", "egg shell waste",
        "గుడ్డు", "గుడ్డు పొట్లు", "గుడ్డు తొక్కలు",
        "अंडा", "अंडे के छिलके"
    ],

    # ☕ Tea Waste (Household)
    "tea": [
        "tea", "tea waste", "tea leaves", "chai", "chai waste",
        "టీ", "టీ పొడి", "టీ వ్యర్థం",
        "चाय", "चाय की पत्ती", "चाय कचरा"
    ],

    # ☕ Coffee Grounds (Household)
    "coffee": [
        "coffee", "coffee waste", "coffee grounds",
        "కాఫీ", "కాఫీ పొడి", "కాఫీ వ్యర్థం",
        "कॉफी", "कॉफी पाउडर", "कॉफी कचरा"
    ],

    # 🍌 Banana Peels (Household)
    "banana": [
        "banana", "banana peels", "banana waste",
        "అరటి", "అరటి తొక్కలు", "అరటి వ్యర్థం",
        "केला", "केले के छिलके", "केले का कचरा"
    ],

    # 🍂 Dry Leaves (Household)
    "leaf": [
        "leaf", "leaves", "dry leaves", "leaf waste",
        "ఆకు", "ఎండు ఆకులు", "ఆకుల వ్యర్థం",
        "पत्ता", "सूखे पत्ते", "पत्तों का कचरा"
    ],

    # 📄 Paper Waste (Household)
    "paper": [
        "paper", "paper waste", "paper trash",
        "కాగితం", "కాగిత వ్యర్థాలు",
        "कागज़", "कागज़ कचरा"
    ],

    # 💧 Rice Water (Household)
    "rice_water": [
        "rice water",
        "బియ్యం కడిగిన నీరు",
        "चावल का पानी"
    ],
    "paddy_husk": [
        "paddy husk", "rice husk",
        "వరి పొట్టు", "బియ్యం పొట్టు",
        "धान की भूसी", "चावल की भूसी"
    ],

    # 🥥 Coconut Husk
    "coconut_husk": [
        "coconut husk", "coco husk", "coir waste",
        "కొబ్బరి పొట్టు", "కొబ్బరి నారు",
        "नारियल का रेशा", "कोयर कचरा"
    ],

    # 🌿 Neem Leaves
    "neem_leaves": [
        "neem leaves", "neem waste",
        "వేప ఆకులు", "వేప చెట్టు ఆకులు",
        "नीम की पत्तियाँ", "नीम पत्ते"
    ]
}


# -------------------------------------------------
# 🔹 VEGETABLE LISTS FOR COMPOSTING
# -------------------------------------------------

# Farming vegetables that can be composted
FARMING_VEGETABLES = [
    {"name": {"en": "Tomato", "te": "టొమాటో"}, "explanation": {"en": "Tomato waste can be composted to create rich compost for plants.", "te": "టొమాటోల వ్యర్థాలను కంపోస్ట్ చేయడం వల్ల మంచి ఎరువు వస్తుంది. ఇది పంటలకు ఆహారం ఇస్తుంది."}},
    {"name": {"en": "Onion", "te": "ఉల్లిపాయ"}, "explanation": {"en": "Onion waste can be mixed into compost to enrich the soil.", "te": "ఉల్లిపాయ వ్యర్థాలు కంపోస్ట్ లో మిళితం చేసి మట్టిని సారవంతం చేయవచ్చు."}},
    {"name": {"en": "Garlic", "te": "వెండాకం"}, "explanation": {"en": "Garlic waste helps improve soil health when composted.", "te": "వెండాకం వ్యర్థాలు ఎరువులో మిళితం చేసి మట్టి ఆరోగ్యాన్ని మెరుగుపరుస్తాయి."}},
    {"name": {"en": "Carrot", "te": "గాజర"}, "explanation": {"en": "Carrot waste adds nutrients to compost.", "te": "గాజర వ్యర్థాలు కంపోస్ట్ చేయడం వల్ల పోషకాలు అధికంగా ఉంటాయి."}},
    {"name": {"en": "Beetroot", "te": "బీట్రూట్"}, "explanation": {"en": "Beetroot waste can be used in garden compost.", "te": "బీట్రూట్ వ్యర్థాలు ఎరువులో మిళితం చేసి తోటలకు వాడవచ్చు."}},
    {"name": {"en": "Chili", "te": "మిర్చి"}, "explanation": {"en": "Chili waste enriches compost.", "te": "మిర్చి వ్యర్థాలు కంపోస్ట్ లో ఉపయోగించి మట్టిని సారవంతం చేయండి."}},
    {"name": {"en": "Brinjal", "te": "బంగాళాదుంప"}, "explanation": {"en": "Brinjal waste is good for composting.", "te": "బంగాళాదుంప వ్యర్థాలు ఎరువు తయారీకి అనుకూలంగా ఉంటాయి."}},
    {"name": {"en": "Lady Finger", "te": "బెండకాయ"}, "explanation": {"en": "Lady finger waste provides nutrients to plants.", "te": "బెండకాయ వ్యర్థాలు కంపోస్ట్ చేయడం వల్ల పంటలకు ఆహారం ఇస్తుంది."}},
    {"name": {"en": "Cucumber", "te": "దోసకాయ"}, "explanation": {"en": "Cucumber waste improves soil health.", "te": "దోసకాయ వ్యర్థాలు ఎరువులో మిళితం చేసి మట్టి ఆరోగ్యాన్ని మెరుగుపరుస్తాయి."}},
    {"name": {"en": "Bottle Gourd", "te": "సొరకాయ"}, "explanation": {"en": "Bottle gourd waste can be composted.", "te": "సొరకాయ వ్యర్థాలు కంపోస్ట్ లో ఉపయోగించి తోటలకు వాడవచ్చు."}},
    {"name": {"en": "Snake Gourd", "te": "అనపకాయ"}, "explanation": {"en": "Snake gourd waste helps in composting.", "te": "అనపకాయ వ్యర్థాలు ఎరువు తయారీలో సహాయపడతాయి."}},
    {"name": {"en": "Bitter Gourd", "te": "బీరకాయ"}, "explanation": {"en": "Bitter gourd waste enriches soil.", "te": "బీరకాయ వ్యర్థాలు మట్టిని సారవంతం చేయడానికి ఉపయోగపడతాయి."}},
    {"name": {"en": "Bitter Melon", "te": "గోతుంప"}, "explanation": {"en": "Bitter melon waste adds nutrients.", "te": "గోతుంప వ్యర్థాలు కంపోస్ట్ చేయడం వల్ల పోషకాలు అధికంగా ఉంటాయి."}},
    {"name": {"en": "Drumstick", "te": "ముల్లంకాయ"}, "explanation": {"en": "Drumstick waste provides nutrients.", "te": "ముల్లంకాయ వ్యర్థాలు ఎరువులో మిళితం చేసి పంటలకు ఆహారం ఇస్తుంది."}},
    {"name": {"en": "Bitter Melon", "te": "కాకరకాయ"}, "explanation": {"en": "Bitter melon waste improves soil.", "te": "కాకరకాయ వ్యర్థాలు కంపోస్ట్ లో ఉపయోగించి మట్టి ఆరోగ్యాన్ని మెరుగుపరుస్తాయి."}},
    {"name": {"en": "Spinach", "te": "పాలకూర"}, "explanation": {"en": "Spinach waste is good for compost.", "te": "పాలకూర వ్యర్థాలు ఎరువు తయారీకి అనుకూలంగా ఉంటాయి."}},
    {"name": {"en": "Amaranth", "te": "బచ్చలి కూర"}, "explanation": {"en": "Amaranth waste provides nutrients.", "te": "బచ్చలి కూర వ్యర్థాలు కంపోస్ట్ చేయడం వల్ల పోషకాలు ఇస్తుంది."}},
    {"name": {"en": "Fenugreek Leaves", "te": "మెంతి కూర"}, "explanation": {"en": "Fenugreek waste can be composted.", "te": "మెంతి కూర వ్యర్థాలు ఎరువులో మిళితం చేసి తోటలకు వాడవచ్చు."}},
    {"name": {"en": "Coriander", "te": "కొత్తిమీర"}, "explanation": {"en": "Coriander waste enriches soil.", "te": "కొత్తిమీర వ్యర్థాలు కంపోస్ట్ లో ఉపయోగించి మట్టిని సారవంతం చేయండి."}},
    {"name": {"en": "Curry Leaves", "te": "కరివేపాకు"}, "explanation": {"en": "Curry leaves waste helps in composting.", "te": "కరివేపాకు వ్యర్థాలు ఎరువు తయారీలో సహాయపడతాయి."}},
    {"name": {"en": "Potato", "te": "ఆలూగడ్డ"}, "explanation": {"en": "Potato waste provides nutrients.", "te": "ఆలూగడ్డ వ్యర్థాలు కంపోస్ట్ చేయడం వల్ల పంటలకు ఆహారం ఇస్తుంది."}},
    {"name": {"en": "Sweet Potato", "te": "గడ్డి"}, "explanation": {"en": "Sweet potato waste improves soil.", "te": "గడ్డి వ్యర్థాలు ఎరువులో మిళితం చేసి మట్టి ఆరోగ్యాన్ని మెరుగుపరుస్తాయి."}},
    {"name": {"en": "Cabbage", "te": "క్యాబేజ్"}, "explanation": {"en": "Cabbage waste can be composted.", "te": "క్యాబేజ్ వ్యర్థాలు కంపోస్ట్ లో ఉపయోగించి తోటలకు వాడవచ్చు."}},
    {"name": {"en": "Cauliflower", "te": "ఫ్లవర్"}, "explanation": {"en": "Cauliflower waste is good for compost.", "te": "ఫ్లవర్ వ్యర్థాలు ఎరువు తయారీకి అనుకూలంగా ఉంటాయి."}},
    {"name": {"en": "Broccoli", "te": "బ్రోకోలీ"}, "explanation": {"en": "Broccoli waste adds nutrients.", "te": "బ్రోకోలీ వ్యర్థాలు కంపోస్ట్ చేయడం వల్ల పోషకాలు అధికంగా ఉంటాయి."}},
    {"name": {"en": "Beans", "te": "బీన్స్"}, "explanation": {"en": "Beans waste provides nutrients.", "te": "బీన్స్ వ్యర్థాలు ఎరువులో మిళితం చేసి పంటలకు ఆహారం ఇస్తుంది."}},
    {"name": {"en": "Peas", "te": "పీస్"}, "explanation": {"en": "Peas waste enriches soil.", "te": "పీస్ వ్యర్థాలు కంపోస్ట్ లో ఉపయోగించి మట్టిని సారవంతం చేయండి."}},
    {"name": {"en": "Radish", "te": "రాడిష్"}, "explanation": {"en": "Radish waste helps in composting.", "te": "రాడిష్ వ్యర్థాలు ఎరువు తయారీలో సహాయపడతాయి."}},
    {"name": {"en": "Leek", "te": "లీక్"}, "explanation": {"en": "Leek waste can be composted.", "te": "లీక్ వ్యర్థాలు కంపోస్ట్ చేయడం వల్ల తోటలకు వాడవచ్చు."}},
    {"name": {"en": "Spinach", "te": "స్పినాచ్"}, "explanation": {"en": "Spinach waste improves soil.", "te": "స్పినాచ్ వ్యర్థాలు ఎరువులో మిళితం చేసి మట్టి ఆరోగ్యాన్ని మెరుగుపరుస్తాయి."}}
]

# Household vegetables that can be composted
HOUSEHOLD_VEGETABLES = FARMING_VEGETABLES  # Same for now, can customize later


# -------------------------------------------------
# 🔹 HELPER FUNCTIONS
# -------------------------------------------------

def get_dataset(mode):
    """Return dataset based on mode"""
    return farmerDataset if mode == "farmer" else householdDataset


def detect_topic(message):
    """Detect topic from keyword dictionary"""
    msg = message.lower()
    for topic, words in RELATED_KEYWORDS.items():
        for w in words:
            if w.lower() in msg:
                return topic
    return None


def find_items(message, mode):
    """Find exact or related items"""
    dataset = get_dataset(mode)
    msg = message.lower()

    # 1️⃣ Exact name match (any language)
    for item in dataset:
        for lang in ["en", "te", "hi"]:
            if item["name"][lang].lower() in msg:
                return [item]

    # 2️⃣ Related keyword match
    topic = detect_topic(msg)
    results = []

    if topic:
        for item in dataset:
            for lang in ["en", "te", "hi"]:
                if any(k.lower() in item["name"][lang].lower()
                       for k in RELATED_KEYWORDS[topic]):
                    results.append(item)

    return results


def format_item(item, lang):
    """Prepare response in selected language"""
    return {
        "name": item["name"][lang],
        "conversion": item["conversion"][lang],
        "time": item["time"][lang],
        "howToDo": item["howToDo"][lang],
        "dos": item["dos"][lang],
        "donts": item["donts"][lang],
        "diseaseImpact": item["diseaseImpact"][lang],
        "effortLevel": item["effortLevel"][lang],
        "whereToDo": item["whereToDo"][lang],
        "ecoBenefit": item["ecoBenefit"][lang]
    }


# -------------------------------------------------
# 🔹 ROUTES
# -------------------------------------------------

@app.route("/", methods=["GET"])
def home():
    return "🌱 Waste to Value Chatbot Backend Running"


@app.route("/chat", methods=["POST"])
def chat():
    """
    INPUT JSON:
    {
      "message": "చెరువు మట్టిని ఎలా ఉపయోగించాలి?",
      "mode": "farmer",
      "lang": "te"
    }
    """

    data = request.get_json()
    message = data.get("message", "")
    mode = data.get("mode", "household")
    lang = data.get("lang", "en")

    # Special handling for vegetables list
    if "వయార్ధాలు" in message or "vayardhalu" in message.lower() or "vegetables" in message.lower():
        vegetables = FARMING_VEGETABLES if mode == "farmer" else HOUSEHOLD_VEGETABLES
        veg_results = []
        for veg in vegetables:
            veg_results.append({
                "name": veg["name"][lang],
                "conversion": "కంపోస్ట్" if lang == "te" else "Compost",
                "time": "",
                "howToDo": [veg["explanation"][lang]],
                "dos": ["వ్యర్థాలను చిన్న ముక్కలుగా చేయండి", "మట్టితో కలపండి"] if lang == "te" else ["Chop waste", "Mix with soil"],
                "donts": ["కాల్చకూడదు", "ప్లాస్టిక్ కలపకూడదు"] if lang == "te" else ["Don't burn", "Don't add plastic"],
                "diseaseImpact": "మట్టి వ్యాధులు తగ్గుతాయి" if lang == "te" else "Reduces soil diseases",
                "effortLevel": "తక్కువ" if lang == "te" else "Low",
                "whereToDo": "తోట" if lang == "te" else "Garden",
                "ecoBenefit": "పర్యావరణ సంరక్షణ" if lang == "te" else "Environment friendly"
            })
        return jsonify({
            "error": False,
            "mode": mode,
            "count": len(veg_results),
            "results": veg_results
        })

    matched_items = find_items(message, mode)

    if not matched_items:
        # Check vegetables for individual
        vegetables = FARMING_VEGETABLES if mode == "farmer" else HOUSEHOLD_VEGETABLES
        for veg in vegetables:
            if any(word in veg["name"]["en"].lower() or word in veg["name"]["te"].lower() for word in message.lower().split()):
                matched_items = [{
                    "name": {"en": veg["name"]["en"], "te": veg["name"]["te"], "hi": veg["name"]["en"]},  # hi fallback to en
                    "conversion": {"en": "Compost", "te": "కంపోస్ట్", "hi": "खाद"},
                    "time": {"en": "", "te": "", "hi": ""},
                    "howToDo": {"en": [veg["explanation"]["en"]], "te": [veg["explanation"]["te"]], "hi": [veg["explanation"]["en"]]},
                    "dos": {"en": ["Chop waste", "Mix with soil"], "te": ["వ్యర్థాలను చిన్న ముక్కలుగా చేయండి", "మట్టితో కలపండి"], "hi": ["कचरा काटें", "मिट्टी के साथ मिलाएं"]},
                    "donts": {"en": ["Don't burn", "Don't add plastic"], "te": ["కాల్చకూడదు", "ప్లాస్టిక్ కలపకూడదు"], "hi": ["न जलाएं", "प्लास्टिक न डालें"]},
                    "diseaseImpact": {"en": "Reduces soil diseases", "te": "మట్టి వ్యాధులు తగ్గుతాయి", "hi": "मिट्टी के रोग कम होते हैं"},
                    "effortLevel": {"en": "Low", "te": "తక్కువ", "hi": "कम"},
                    "whereToDo": {"en": "Garden", "te": "తోట", "hi": "बाग"},
                    "ecoBenefit": {"en": "Environment friendly", "te": "పర్యావరణ అనుకూల", "hi": "पर्यावरण अनुकूल"}
                }]
                break

    if not matched_items:
        return jsonify({
            "error": True,
            "response": {
                "en": "Sorry, no related waste items found.",
                "te": "క్షమించండి, సంబంధిత వ్యర్థాలు కనబడలేదు.",
                "hi": "क्षमा करें, संबंधित कचरा नहीं मिला।"
            }[lang]
        })

    return jsonify({
        "error": False,
        "mode": mode,
        "count": len(matched_items),
        "results": [format_item(item, lang) for item in matched_items]
    })


# -------------------------------------------------
# 🔹 RUN SERVER
# -------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
