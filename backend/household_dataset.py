# 🏠 HOUSEHOLD DATASET – Waste to Value Project
# Supported Languages: English (en), Telugu (te), Hindi (hi)

household_dataset = [

    # 1️⃣ Vegetable Peels
    {
        "id": 1,
        "type": "household",
        "name": {"en": "Vegetable Peels", "te": "కూరగాయల తొక్కలు", "hi": "सब्ज़ी के छिलके"},
        "conversion": {"en": "Kitchen Compost", "te": "ఇంటి కంపోస్ట్", "hi": "घरेलू खाद"},
        "time": {"en": "20–30 days", "te": "20–30 రోజులు", "hi": "20–30 दिन"},
        "howToDo": {
            "en": ["Collect peels", "Cut small", "Add to bin", "Sprinkle water", "Mix every 5 days"],
            "te": ["తొక్కలు సేకరించాలి", "చిన్నగా చేయాలి", "బిన్‌లో వేయాలి", "నీరు చల్లాలి", "5 రోజులకు కలపాలి"],
            "hi": ["छिलके इकट्ठा करें", "छोटा काटें", "डिब्बे में डालें", "पानी छिड़कें", "5 दिन में मिलाएं"]
        },
        "dos": {"en": ["Cover bin"], "te": ["బిన్ మూసివేయాలి"], "hi": ["डिब्बा ढकें"]},
        "donts": {"en": ["No plastic"], "te": ["ప్లాస్టిక్ వద్దు"], "hi": ["प्लास्टिक न डालें"]},
        "diseaseImpact": {
            "en": "Improves soil microbes",
            "te": "మట్టిలో సూక్ష్మజీవులు పెరుగుతాయి",
            "hi": "मिट्टी के जीवाणु बढ़ते हैं"
        },
        "effortLevel": {"en": "Low", "te": "తక్కువ", "hi": "कम"},
        "whereToDo": {"en": "Kitchen/Balcony", "te": "వంటగది/బాల్కనీ", "hi": "रसोई/बालकनी"},
        "turningFrequency": {"en": "Every 5 days", "te": "5 రోజులకు", "hi": "5 दिन में"},
        "waterRequirement": {"en": "Low", "te": "తక్కువ", "hi": "कम"},
        "finalUse": {"en": "Home plants", "te": "ఇంటి మొక్కలు", "hi": "घर के पौधे"},
        "commonMistakes": {
            "en": ["Adding plastic"],
            "te": ["ప్లాస్టిక్ వేయడం"],
            "hi": ["प्लास्टिक डालना"]
        },
        "ecoBenefit": {
            "en": "Reduces kitchen waste",
            "te": "ఇంటి వ్యర్థాలు తగ్గుతాయి",
            "hi": "रसोई कचरा कम होता है"
        }
    },

    # 2️⃣ Fruit Peels
    {
        "id": 2,
        "type": "household",
        "name": {"en": "Fruit Peels", "te": "పండ్ల తొక్కలు", "hi": "फलों के छिलके"},
        "conversion": {"en": "Compost", "te": "కంపోస్ట్", "hi": "खाद"},
        "time": {"en": "15–25 days", "te": "15–25 రోజులు", "hi": "15–25 दिन"},
        "howToDo": {
            "en": ["Chop peels", "Mix dry leaves", "Add to bin", "Cover"],
            "te": ["ముక్కలు చేయాలి", "ఎండు ఆకులతో కలపాలి", "బిన్‌లో వేయాలి", "మూసివేయాలి"],
            "hi": ["काटें", "सूखे पत्तों से मिलाएं", "डिब्बे में डालें", "ढकें"]
        },
        "dos": {"en": ["Mix dry waste"], "te": ["ఎండు వ్యర్థాలు కలపాలి"], "hi": ["सूखे कचरे से मिलाएं"]},
        "donts": {"en": ["Do not leave open"], "te": ["తెరిచి ఉంచవద్దు"], "hi": ["खुला न रखें"]},
        "diseaseImpact": {
            "en": "Improves plant growth",
            "te": "మొక్కల పెరుగుదల మెరుగవుతుంది",
            "hi": "पौधों की वृद्धि बढ़ती है"
        },
        "effortLevel": {"en": "Low", "te": "తక్కువ", "hi": "कम"},
        "whereToDo": {"en": "Home compost bin", "te": "ఇంటి బిన్", "hi": "घरेलू डिब्बा"},
        "turningFrequency": {"en": "Every 7 days", "te": "7 రోజులకు", "hi": "7 दिन में"},
        "waterRequirement": {"en": "Low", "te": "తక్కువ", "hi": "कम"},
        "finalUse": {"en": "Flower pots", "te": "పూల కుండీలు", "hi": "गमले"},
        "commonMistakes": {
            "en": ["Not covering"],
            "te": ["మూసివేయకపోవడం"],
            "hi": ["ढकना नहीं"]
        },
        "ecoBenefit": {
            "en": "Prevents food waste dumping",
            "te": "ఆహార వ్యర్థాలు తగ్గుతాయి",
            "hi": "खाद्य कचरा कम होता है"
        }
    },

    # 3️⃣ Egg Shells
    {
        "id": 3,
        "type": "household",
        "name": {"en": "Egg Shells", "te": "గుడ్డు పొట్లు", "hi": "अंडे के छिलके"},
        "conversion": {"en": "Calcium Fertilizer", "te": "కాల్షియం ఎరువు", "hi": "कैल्शियम खाद"},
        "time": {"en": "7–10 days", "te": "7–10 రోజులు", "hi": "7–10 दिन"},
        "howToDo": {
            "en": ["Wash shells", "Dry", "Grind powder", "Mix with soil"],
            "te": ["కడగాలి", "ఎండబెట్టాలి", "పొడిగా చేయాలి", "మట్టితో కలపాలి"],
            "hi": ["धोएं", "सुखाएं", "पीसें", "मिट्टी में मिलाएं"]
        },
        "dos": {"en": ["Grind well"], "te": ["పొడిగా చేయాలి"], "hi": ["अच्छी तरह पीसें"]},
        "donts": {"en": ["Do not use whole"], "te": ["మొత్తంగా వేయవద్దు"], "hi": ["पूरे न डालें"]},
        "diseaseImpact": {
            "en": "Prevents calcium deficiency",
            "te": "కాల్షియం లోపం నివారిస్తుంది",
            "hi": "कैल्शियम की कमी रोकता है"
        },
        "effortLevel": {"en": "Low", "te": "తక్కువ", "hi": "कम"},
        "whereToDo": {"en": "Home garden", "te": "ఇంటి తోట", "hi": "घर का बगीचा"},
        "turningFrequency": {"en": "Not required", "te": "అవసరం లేదు", "hi": "आवश्यक नहीं"},
        "waterRequirement": {"en": "None", "te": "లేదు", "hi": "नहीं"},
        "finalUse": {"en": "Flowering plants", "te": "పూల మొక్కలు", "hi": "फूल वाले पौधे"},
        "commonMistakes": {
            "en": ["Using unwashed shells"],
            "te": ["కడగని పొట్లు"],
            "hi": ["बिना धोए उपयोग"]
        },
        "ecoBenefit": {
            "en": "Natural calcium source",
            "te": "సహజ కాల్షియం మూలం",
            "hi": "प्राकृतिक कैल्शियम स्रोत"
        }
    },

    # 4️⃣ Tea Waste
    {
        "id": 4,
        "type": "household",
        "name": {"en": "Tea Waste", "te": "టీ పొడి", "hi": "चाय की पत्ती"},
        "conversion": {"en": "Compost", "te": "కంపోస్ట్", "hi": "खाद"},
        "time": {"en": "15–20 days", "te": "15–20 రోజులు", "hi": "15–20 दिन"},
        "howToDo": {
            "en": ["Dry tea waste", "Mix soil", "Add to compost"],
            "te": ["టీ పొడిని ఎండబెట్టాలి", "మట్టితో కలపాలి", "కంపోస్ట్‌లో వేయాలి"],
            "hi": ["चाय पत्ती सुखाएं", "मिट्टी से मिलाएं", "कम्पोस्ट में डालें"]
        },
        "dos": {"en": ["Use small quantity"], "te": ["తక్కువగా వాడాలి"], "hi": ["कम मात्रा में उपयोग"]},
        "donts": {"en": ["No sugar"], "te": ["చక్కెర వద్దు"], "hi": ["चीनी न डालें"]},
        "diseaseImpact": {
            "en": "Improves soil structure",
            "te": "నేల నిర్మాణం మెరుగవుతుంది",
            "hi": "मिट्टी की संरचना सुधरती है"
        },
        "effortLevel": {"en": "Low", "te": "తక్కువ", "hi": "कम"},
        "whereToDo": {"en": "Kitchen bin", "te": "ఇంటి బిన్", "hi": "घर का डिब्बा"},
        "turningFrequency": {"en": "Every 7 days", "te": "7 రోజులకు", "hi": "7 दिन में"},
        "waterRequirement": {"en": "Low", "te": "తక్కువ", "hi": "कम"},
        "finalUse": {"en": "Indoor plants", "te": "ఇంటి మొక్కలు", "hi": "घर के पौधे"},
        "commonMistakes": {
            "en": ["Adding wet tea"],
            "te": ["తడి టీ వేయడం"],
            "hi": ["गीली चाय डालना"]
        },
        "ecoBenefit": {
            "en": "Reuses daily kitchen waste",
            "te": "రోజువారీ వ్యర్థాల వినియోగం",
            "hi": "दैनिक कचरे का उपयोग"
        }
    },

    # 5️⃣ Coffee Grounds
    {
        "id": 5,
        "type": "household",
        "name": {"en": "Coffee Grounds", "te": "కాఫీ పొడి", "hi": "कॉफी पाउडर"},
        "conversion": {"en": "Soil Conditioner", "te": "నేల సంస్కారకం", "hi": "मिट्टी सुधारक"},
        "time": {"en": "15–20 days", "te": "15–20 రోజులు", "hi": "15–20 दिन"},
        "howToDo": {
            "en": ["Dry coffee grounds", "Mix compost", "Apply to soil"],
            "te": ["ఎండబెట్టాలి", "కంపోస్ట్‌తో కలపాలి", "మట్టిలో వేయాలి"],
            "hi": ["सुखाएं", "खाद से मिलाएं", "मिट्टी में डालें"]
        },
        "dos": {"en": ["Use occasionally"], "te": ["అప్పుడప్పుడు వాడాలి"], "hi": ["कभी-कभी उपयोग"]},
        "donts": {"en": ["Do not overuse"], "te": ["అధికంగా వాడవద్దు"], "hi": ["अधिक न डालें"]},
        "diseaseImpact": {
            "en": "Improves soil microbes",
            "te": "మట్టిలో సూక్ష్మజీవులు పెరుగుతాయి",
            "hi": "मिट्टी के जीवाणु बढ़ते हैं"
        },
        "effortLevel": {"en": "Low", "te": "తక్కువ", "hi": "कम"},
        "whereToDo": {"en": "Balcony garden", "te": "బాల్కనీ తోట", "hi": "बालकनी गार्डन"},
        "turningFrequency": {"en": "Not required", "te": "అవసరం లేదు", "hi": "आवश्यक नहीं"},
        "waterRequirement": {"en": "Low", "te": "తక్కువ", "hi": "कम"},
        "finalUse": {"en": "Acid-loving plants", "te": "ఆమ్ల మొక్కలు", "hi": "अम्लीय पौधे"},
        "commonMistakes": {
            "en": ["Using wet grounds"],
            "te": ["తడి కాఫీ వాడటం"],
            "hi": ["गीली कॉफी डालना"]
        },
        "ecoBenefit": {
            "en": "Improves soil fertility naturally",
            "te": "సహజంగా నేల సారవంతం",
            "hi": "प्राकृतिक मिट्टी सुधार"
        }
    },

    # 6️⃣ Banana Peels
    {
        "id": 6,
        "type": "household",
        "name": {"en": "Banana Peels", "te": "అరటి తొక్కలు", "hi": "केले के छिलके"},
        "conversion": {"en": "Potassium Compost", "te": "పొటాషియం కంపోస్ట్", "hi": "पोटैशियम खाद"},
        "time": {"en": "15–20 days", "te": "15–20 రోజులు", "hi": "15–20 दिन"},
        "howToDo": {
            "en": ["Chop peels", "Mix dry leaves", "Add to bin", "Cover", "Turn weekly"],
            "te": ["ముక్కలు చేయాలి", "ఎండు ఆకులతో కలపాలి", "బిన్‌లో వేయాలి", "మూసివేయాలి", "వారానికి తిప్పాలి"],
            "hi": ["काटें", "सूखे पत्तों से मिलाएं", "डिब्बे में डालें", "ढकें", "हफ्ते में पलटें"]
        },
        "dos": {"en": ["Cut small"], "te": ["చిన్నగా చేయాలి"], "hi": ["छोटा काटें"]},
        "donts": {"en": ["Do not overload"], "te": ["అధికంగా వేయవద్దు"], "hi": ["ज्यादा न डालें"]},
        "diseaseImpact": {
            "en": "Boosts plant immunity",
            "te": "మొక్కల రోగనిరోధక శక్తి పెరుగుతుంది",
            "hi": "पौधों की प्रतिरोधक क्षमता बढ़ती है"
        },
        "effortLevel": {"en": "Low", "te": "తక్కువ", "hi": "कम"},
        "whereToDo": {"en": "Kitchen bin", "te": "ఇంటి బిన్", "hi": "घरेलू डिब्बा"},
        "turningFrequency": {"en": "Every 7 days", "te": "7 రోజులకు", "hi": "7 दिन में"},
        "waterRequirement": {"en": "Low", "te": "తక్కువ", "hi": "कम"},
        "finalUse": {"en": "Fruit plants", "te": "పండ్ల మొక్కలు", "hi": "फल वाले पौधे"},
        "commonMistakes": {
            "en": ["Leaving uncovered"],
            "te": ["తెరిచి ఉంచడం"],
            "hi": ["खुला छोड़ना"]
        },
        "ecoBenefit": {
            "en": "Reduces kitchen organic waste",
            "te": "సేంద్రియ వ్యర్థాలు తగ్గుతాయి",
            "hi": "जैविक कचरा कम होता है"
        }
    },

    # 7️⃣ Dry Leaves
    {
        "id": 7,
        "type": "household",
        "name": {"en": "Dry Leaves", "te": "ఎండు ఆకులు", "hi": "सूखे पत्ते"},
        "conversion": {"en": "Carbon Compost", "te": "కార్బన్ కంపోస్ట్", "hi": "कार्बन खाद"},
        "time": {"en": "30–40 days", "te": "30–40 రోజులు", "hi": "30–40 दिन"},
        "howToDo": {
            "en": ["Collect leaves", "Crush", "Layer with wet waste", "Water lightly", "Turn every 10 days"],
            "te": ["ఆకులు సేకరించాలి", "నూరాలి", "తడి వ్యర్థాలతో పొరలు", "నీరు చల్లాలి", "10 రోజులకు తిప్పాలి"],
            "hi": ["पत्ते इकट्ठा करें", "कुचलें", "गीले कचरे से परत", "पानी छिड़कें", "10 दिन में पलटें"]
        },
        "dos": {"en": ["Use as base layer"], "te": ["బేస్ పొరగా వాడాలి"], "hi": ["आधार परत में उपयोग"]},
        "donts": {"en": ["Do not burn"], "te": ["కాల్చవద్దు"], "hi": ["न जलाएं"]},
        "diseaseImpact": {
            "en": "Improves soil structure",
            "te": "నేల నిర్మాణం మెరుగవుతుంది",
            "hi": "मिट्टी की संरचना सुधरती है"
        },
        "effortLevel": {"en": "Low", "te": "తక్కువ", "hi": "कम"},
        "whereToDo": {"en": "Garden/backyard", "te": "తోట/వెనుక భాగం", "hi": "बगीचा/पिछवाड़ा"},
        "turningFrequency": {"en": "Every 10 days", "te": "10 రోజులకు", "hi": "10 दिन में"},
        "waterRequirement": {"en": "Low", "te": "తక్కువ", "hi": "कम"},
        "finalUse": {"en": "All garden plants", "te": "తోట మొక్కలు", "hi": "बगीचे के पौधे"},
        "commonMistakes": {
            "en": ["Burning leaves"],
            "te": ["ఆకులు కాల్చడం"],
            "hi": ["पत्ते जलाना"]
        },
        "ecoBenefit": {
            "en": "Prevents air pollution",
            "te": "వాయు కాలుష్యం తగ్గుతుంది",
            "hi": "वायु प्रदूषण कम होता है"
        }
    },

    # 8️⃣ Paper Waste
    {
        "id": 8,
        "type": "household",
        "name": {"en": "Paper Waste", "te": "కాగిత వ్యర్థాలు", "hi": "कागज़ कचरा"},
        "conversion": {"en": "Compost / Recycling", "te": "కంపోస్ట్ / రీసైకిల్", "hi": "खाद / रीसायक्लिंग"},
        "time": {"en": "30–40 days", "te": "30–40 రోజులు", "hi": "30–40 दिन"},
        "howToDo": {
            "en": ["Tear paper", "Soak in water", "Mix wet waste", "Add to bin"],
            "te": ["కాగితం చించాలి", "నీటిలో నానబెట్టాలి", "తడి వ్యర్థాలతో కలపాలి", "బిన్‌లో వేయాలి"],
            "hi": ["कागज़ फाड़ें", "पानी में भिगोएं", "गीले कचरे से मिलाएं", "डिब्बे में डालें"]
        },
        "dos": {"en": ["Use plain paper"], "te": ["సాధారణ కాగితం"], "hi": ["सादा कागज़"]},
        "donts": {"en": ["No glossy paper"], "te": ["మెరిసే కాగితం వద్దు"], "hi": ["चमकदार कागज़ न डालें"]},
        "diseaseImpact": {
            "en": "Improves compost aeration",
            "te": "గాలి ప్రసరణ మెరుగవుతుంది",
            "hi": "हवा संचार बढ़ता है"
        },
        "effortLevel": {"en": "Low", "te": "తక్కువ", "hi": "कम"},
        "whereToDo": {"en": "Home compost bin", "te": "ఇంటి బిన్", "hi": "घरेलू डिब्बा"},
        "turningFrequency": {"en": "Every 7–10 days", "te": "7–10 రోజులకు", "hi": "7–10 दिन में"},
        "waterRequirement": {"en": "Moderate", "te": "మధ్యస్థ", "hi": "मध्यम"},
        "finalUse": {"en": "Garden soil", "te": "తోట మట్టి", "hi": "बगीचे की मिट्टी"},
        "commonMistakes": {
            "en": ["Using printed paper"],
            "te": ["ముద్రిత కాగితం"],
            "hi": ["छपा कागज़"]
        },
        "ecoBenefit": {
            "en": "Reduces landfill waste",
            "te": "ల్యాండ్‌ఫిల్ వ్యర్థాలు తగ్గుతాయి",
            "hi": "लैंडफिल कचरा कम होता है"
        }
    },

    # 9️⃣ Rice Water
    {
        "id": 9,
        "type": "household",
        "name": {"en": "Rice Water", "te": "బియ్యం కడిగిన నీరు", "hi": "चावल का पानी"},
        "conversion": {"en": "Liquid Organic Fertilizer", "te": "ద్రవ సేంద్రియ ఎరువు", "hi": "तरल जैविक खाद"},
        "time": {"en": "1–2 days", "te": "1–2 రోజులు", "hi": "1–2 दिन"},
        "howToDo": {
            "en": ["Collect rice water", "Ferment 24 hrs", "Dilute", "Apply to soil"],
            "te": ["నీరు సేకరించాలి", "24 గంటలు ఉంచాలి", "నీటితో కలపాలి", "మట్టిలో పోయాలి"],
            "hi": ["पानी लें", "24 घंटे रखें", "पानी मिलाएं", "मिट्टी में डालें"]
        },
        "dos": {"en": ["Dilute before use"], "te": ["నీరు కలపాలి"], "hi": ["पानी में मिलाएं"]},
        "donts": {"en": ["Do not store long"], "te": ["ఎక్కువ రోజులు ఉంచవద్దు"], "hi": ["लंबे समय तक न रखें"]},
        "diseaseImpact": {
            "en": "Improves soil microbes",
            "te": "మట్టిలో సూక్ష్మజీవులు పెరుగుతాయి",
            "hi": "मिट्टी के जीवाणु बढ़ते हैं"
        },
        "effortLevel": {"en": "Very Low", "te": "చాలా తక్కువ", "hi": "बहुत कम"},
        "whereToDo": {"en": "Home garden", "te": "ఇంటి తోట", "hi": "घर का बगीचा"},
        "turningFrequency": {"en": "Not required", "te": "అవసరం లేదు", "hi": "आवश्यक नहीं"},
        "waterRequirement": {"en": "Liquid", "te": "ద్రవం", "hi": "तरल"},
        "finalUse": {"en": "Leafy plants", "te": "ఆకుకూరలు", "hi": "पत्तेदार पौधे"},
        "commonMistakes": {
            "en": ["Using undiluted"],
            "te": ["నీరు కలపకుండా"],
            "hi": ["बिना मिलाए उपयोग"]
        },
        "ecoBenefit": {
            "en": "Zero-waste reuse",
            "te": "సున్నా వ్యర్థ వినియోగం",
            "hi": "शून्य अपशिष्ट उपयोग"
        }
    }

]
