"""
disease_info.py - Disease descriptions, treatment plans, and prevention tips.
All treatment text is preserved exactly from diagnostic_pipeline.ipynb.
All strings are latin-1 safe for fpdf2 compatibility.
"""

DISEASE_DESCRIPTIONS: dict[str, str] = {
    "Apple___Apple_scab": "Apple Scab is a fungal disease caused by Venturia inaequalis producing olive-green to brown lesions on leaves and fruit.",
    "Apple___Black_rot": "Black Rot is caused by Botryosphaeria obtusa, causing circular lesions on fruit and frogeye leaf spots.",
    "Apple___Cedar_apple_rust": "Cedar-Apple Rust requires both apple and cedar/juniper trees to complete its life cycle, caused by Gymnosporangium juniperi-virginianae.",
    "Apple___healthy": "The apple leaf appears healthy with no signs of disease.",
    "Blueberry___healthy": "The blueberry leaf appears healthy with no signs of disease.",
    "Cherry_(including_sour)___Powdery_mildew": "Powdery Mildew is a fungal disease forming white powdery coatings on leaves, shoots, and fruit of cherry trees.",
    "Cherry_(including_sour)___healthy": "The cherry leaf appears healthy with no signs of disease.",
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": "Gray Leaf Spot is caused by Cercospora zeae-maydis, producing rectangular gray-tan lesions parallel to leaf veins.",
    "Corn_(maize)___Common_rust_": "Common Rust is caused by Puccinia sorghi, producing brick-red pustules on both leaf surfaces.",
    "Corn_(maize)___Northern_Leaf_Blight": "Northern Leaf Blight is caused by Exserohilum turcicum, producing long cigar-shaped gray-green lesions.",
    "Corn_(maize)___healthy": "The corn leaf appears healthy with no signs of disease.",
    "Grape___Black_rot": "Grape Black Rot is caused by Guignardia bidwellii, producing tan-brown lesions on leaves and mummifying fruit.",
    "Grape___Esca_(Black_Measles)": "Esca is a complex fungal trunk disease causing tiger-stripe leaf patterns and internal wood discoloration.",
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": "Isariopsis Leaf Spot causes irregular dark brown spots with yellow halos, leading to early defoliation.",
    "Grape___healthy": "The grape leaf appears healthy with no signs of disease.",
    "Orange___Haunglongbing_(Citrus_greening)": "Huanglongbing (Citrus Greening) is a devastating bacterial disease spread by the Asian citrus psyllid. There is no cure.",
    "Peach___Bacterial_spot": "Peach Bacterial Spot is caused by Xanthomonas campestris, causing water-soaked lesions on leaves, fruit, and twigs.",
    "Peach___healthy": "The peach leaf appears healthy with no signs of disease.",
    "Pepper,_bell___Bacterial_spot": "Bacterial Spot on pepper is caused by Xanthomonas spp., producing small water-soaked spots with yellow halos.",
    "Pepper,_bell___healthy": "The bell pepper leaf appears healthy with no signs of disease.",
    "Potato___Early_blight": "Early Blight is caused by Alternaria solani, producing dark brown concentric ring lesions on older leaves.",
    "Potato___Late_blight": "Late Blight is caused by Phytophthora infestans -- the pathogen of the Irish Famine. It causes rapid water-soaked lesions.",
    "Potato___healthy": "The potato leaf appears healthy with no signs of disease.",
    "Raspberry___healthy": "The raspberry leaf appears healthy with no signs of disease.",
    "Soybean___healthy": "The soybean leaf appears healthy with no signs of disease.",
    "Squash___Powdery_mildew": "Powdery Mildew on squash produces white powdery spots on the upper surfaces of leaves, caused by Podosphaera xanthii.",
    "Strawberry___Leaf_scorch": "Leaf Scorch is caused by Diplocarpon earlianum, producing small irregular dark purple spots on the upper leaf surface.",
    "Strawberry___healthy": "The strawberry leaf appears healthy with no signs of disease.",
    "Tomato___Bacterial_spot": "Bacterial Spot is caused by Xanthomonas vesicatoria, creating small water-soaked spots that become dark and scab-like.",
    "Tomato___Early_blight": "Early Blight is caused by Alternaria solani, producing concentric ring lesions on older leaves from the bottom up.",
    "Tomato___Late_blight": "Late Blight is caused by Phytophthora infestans, causing large irregularly shaped water-soaked lesions that turn brown rapidly.",
    "Tomato___Leaf_Mold": "Leaf Mold is caused by Passalora fulva, producing pale greenish-yellow spots on upper surface with olive-green mold below.",
    "Tomato___Septoria_leaf_spot": "Septoria Leaf Spot is caused by Septoria lycopersici, creating small circular spots with dark borders and gray centers.",
    "Tomato___Spider_mites Two-spotted_spider_mite": "Two-Spotted Spider Mites suck plant sap, causing stippling, webbing, and eventual leaf death.",
    "Tomato___Target_Spot": "Target Spot is caused by Corynespora cassiicola, creating brown lesions with concentric rings on leaves, stems, and fruit.",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": "TYLCV is a begomovirus transmitted by the silverleaf whitefly causing severe leaf curling and yellowing. No cure.",
    "Tomato___Tomato_mosaic_virus": "Tomato Mosaic Virus causes mottled light and dark green patterns. Highly infectious, no cure.",
    "Tomato___healthy": "The tomato leaf appears healthy with no signs of disease.",
}

TREATMENT_PLANS: dict[str, list[str]] = {
    "Apple___Apple_scab": [
        "Rake and destroy fallen leaves in autumn to reduce winter survival of the fungus.",
        "Apply captan or myclobutanil fungicides during early spring growth.",
        "Prune trees to open the canopy to sunlight and air circulation.",
    ],
    "Apple___Black_rot": [
        "Remove and destroy all mummified fruit from the tree and ground.",
        "Prune out infected branches and cankers during winter dormancy.",
        "Apply captan-based fungicides starting at the silver tip stage.",
    ],
    "Apple___Cedar_apple_rust": [
        "Remove nearby cedar or juniper trees (the alternate hosts) if possible within a 1-mile radius.",
        "Apply preventative fungicide sprays (like myclobutanil) in early spring.",
        "Plant rust-resistant apple varieties for future orchards.",
    ],
    "Apple___healthy": [
        "No immediate intervention required. Maintain routine preventative care.",
        "Ensure proper annual pruning and optimal soil pH.",
    ],
    "Blueberry___healthy": [
        "No immediate intervention required.",
        "Maintain acidic soil conditions (pH 4.5 to 5.5) and consistent soil moisture.",
    ],
    "Cherry_(including_sour)___Powdery_mildew": [
        "Apply horticultural oils, neem oil, or sulfur-based fungicides.",
        "Prune the tree canopy to increase air circulation and reduce humidity.",
        "Avoid high-nitrogen fertilizers which promote highly susceptible new growth.",
    ],
    "Cherry_(including_sour)___healthy": [
        "No immediate intervention required.",
        "Maintain current watering and preventative dormant oil spray schedules.",
    ],
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": [
        "Implement a 1-to-2 year crop rotation away from corn.",
        "Plow or disc crop residue deep into the soil after harvest to bury the fungus.",
        "Apply foliar fungicides at the tasseling stage if lesions are spreading.",
    ],
    "Corn_(maize)___Common_rust_": [
        "Fungicides are rarely economically necessary unless infection is severe before the silking stage.",
        "Ensure optimal plant spacing for good airflow.",
        "Plant rust-resistant corn hybrids in subsequent seasons.",
    ],
    "Corn_(maize)___Northern_Leaf_Blight": [
        "Bury infected crop debris using deep tillage after harvest.",
        "Apply preventative foliar fungicides like strobilurins if disease appears early.",
        "Select resistant hybrids for future planting.",
    ],
    "Corn_(maize)___healthy": [
        "No disease detected. Maintain optimal nitrogen fertilization.",
        "Monitor for common pests like corn borers.",
    ],
    "Grape___Black_rot": [
        "Meticulously remove and destroy all mummified fruit from the vines and ground.",
        "Apply fungicides (myclobutanil or mancozeb) starting at early bloom until berries begin to color.",
        "Maintain a strict weed control program beneath the vines.",
    ],
    "Grape___Esca_(Black_Measles)": [
        "No chemical cure exists. Prevent spread by disinfecting pruning tools.",
        "Prune out infected wood down to healthy tissue and burn the debris.",
        "Protect large pruning wounds with pruning sealants or fungicides.",
    ],
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": [
        "Improve air circulation by canopy management and leaf removal.",
        "Apply appropriate copper-based or systemic fungicides early in the season.",
        "Rake and destroy fallen leaves to reduce overwintering spores.",
    ],
    "Grape___healthy": [
        "No immediate intervention required.",
        "Maintain structural pruning and canopy management to ensure airflow.",
    ],
    "Orange___Haunglongbing_(Citrus_greening)": [
        "CRITICAL: There is no cure. Immediately remove and destroy the infected tree to save the orchard.",
        "Implement aggressive control of the Asian citrus psyllid (the insect vector).",
        "Coordinate with local agricultural authorities for quarantine protocols.",
    ],
    "Peach___Bacterial_spot": [
        "Apply copper-based bactericides during leaf drop in autumn and before bud swell in spring.",
        "Maintain excellent tree vigor through proper fertilization and watering.",
        "Avoid planting susceptible varieties in windy, sandy locations.",
    ],
    "Peach___healthy": [
        "No immediate intervention required.",
        "Continue routine dormant sprays for peach leaf curl and scale insects.",
    ],
    "Pepper,_bell___Bacterial_spot": [
        "Apply copper-based fungicides immediately at the first sign of lesions.",
        "Avoid working in the field when plants are wet to prevent mechanical spread.",
        "Implement a strict 2-3 year crop rotation away from peppers and tomatoes.",
    ],
    "Pepper,_bell___healthy": [
        "No immediate intervention required.",
        "Maintain consistent soil moisture to prevent blossom end rot.",
    ],
    "Potato___Early_blight": [
        "Ensure plants have adequate nitrogen to delay natural senescence (aging).",
        "Apply protective fungicides (e.g., chlorothalonil) before symptoms become widespread.",
        "Destroy potato vines completely after harvest.",
    ],
    "Potato___Late_blight": [
        "URGENT: Apply specialized late blight fungicides (e.g., mefenoxam) immediately.",
        "Ensure excellent soil drainage; avoid planting in low spots.",
        "Use only certified, disease-free seed potatoes for the next planting.",
    ],
    "Potato___healthy": [
        "No immediate intervention required.",
        "Hill soil around the base of the plant to protect developing tubers from sun exposure.",
    ],
    "Raspberry___healthy": ["No immediate intervention required. Prune out old fruiting canes after harvest."],
    "Soybean___healthy": ["No immediate intervention required. Monitor for aphids and spider mites."],
    "Squash___Powdery_mildew": [
        "Apply sulfur dust, neem oil, or potassium bicarbonate sprays.",
        "Space plants adequately to ensure excellent air circulation.",
        "Water at the base of the plant; avoid wetting the foliage.",
    ],
    "Strawberry___Leaf_scorch": [
        "Remove and destroy heavily infected leaves.",
        "Improve drainage and avoid overhead watering.",
        "Apply a protective fungicide if the infection threatens the fruit yield.",
    ],
    "Strawberry___healthy": ["No immediate intervention required. Maintain a clean straw mulch layer to protect fruit."],
    "Tomato___Bacterial_spot": [
        "Apply copper fungicides combined with mancozeb to slow the spread.",
        "Do not handle plants while wet.",
        "Remove heavily infected plants and rotate crops next season.",
    ],
    "Tomato___Early_blight": [
        "Prune lower leaves to prevent soil-borne spores from splashing onto the plant.",
        "Apply chlorothalonil or copper fungicides preventatively.",
        "Mulch the base of the plant heavily.",
    ],
    "Tomato___Late_blight": [
        "URGENT: Remove and seal infected plants in plastic bags immediately to prevent spore drift.",
        "Apply copper-based fungicides to surrounding healthy plants.",
        "Do not compost infected material.",
    ],
    "Tomato___Leaf_Mold": [
        "Increase ventilation and airflow around the plants drastically.",
        "Reduce greenhouse or local humidity to below 85%.",
        "Apply chlorothalonil or mancozeb at the first sign of yellow spots.",
    ],
    "Tomato___Septoria_leaf_spot": [
        "Remove infected lower leaves immediately to improve air circulation.",
        "Apply chlorothalonil or copper fungicides.",
        "Ensure strict weed control around the base of the plant.",
    ],
    "Tomato___Spider_mites Two-spotted_spider_mite": [
        "Spray plants with a strong stream of water to dislodge the webbing and mites.",
        "Apply horticultural oils or insecticidal soaps thoroughly to the undersides of leaves.",
        "Introduce natural predators like ladybugs or predatory mites.",
    ],
    "Tomato___Target_Spot": [
        "Apply appropriate fungicides (like chlorothalonil) targeting fungal leaf spots.",
        "Improve airflow by spacing plants and pruning suckers.",
        "Avoid overhead irrigation; keep foliage as dry as possible.",
    ],
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": [
        "No cure exists. Immediately uproot and bag infected plants.",
        "Aggressively control the silverleaf whitefly population (the vector) using insecticidal soaps or neem oil.",
        "Use reflective mulches to deter whiteflies.",
    ],
    "Tomato___Tomato_mosaic_virus": [
        "No cure exists. Remove and destroy infected plants immediately.",
        "Wash hands with soap and disinfect tools before touching healthy plants.",
        "Do not use tobacco products near plants, as the virus can be transmitted from tobacco.",
    ],
    "Tomato___healthy": [
        "No immediate intervention required.",
        "Maintain current nutrient and watering schedules. Monitor for hornworms.",
    ],
}

PREVENTION_TIPS: dict[str, str] = {
    "Apple___Apple_scab": "Plant scab-resistant varieties. Ensure good air circulation by proper spacing.",
    "Apple___Black_rot": "Maintain orchard sanitation. Remove all dead wood and mummified fruit.",
    "Apple___Cedar_apple_rust": "Avoid planting apples near junipers/cedars. Use resistant cultivars.",
    "Apple___healthy": "Continue routine monitoring and annual preventative fungicide programs.",
    "Blueberry___healthy": "Maintain soil pH 4.5-5.5. Mulch to retain moisture and suppress weeds.",
    "Cherry_(including_sour)___Powdery_mildew": "Choose resistant varieties. Avoid overhead irrigation.",
    "Cherry_(including_sour)___healthy": "Maintain regular pruning for open canopy and good airflow.",
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": "Rotate crops and use resistant hybrids. Minimize surface residue.",
    "Corn_(maize)___Common_rust_": "Plant early-maturing, rust-resistant hybrids where possible.",
    "Corn_(maize)___Northern_Leaf_Blight": "Use resistant hybrids. Practice crop rotation with non-host crops.",
    "Corn_(maize)___healthy": "Monitor regularly. Practice good field hygiene.",
    "Grape___Black_rot": "Prune for open canopy. Apply fungicides preventatively from early season.",
    "Grape___Esca_(Black_Measles)": "Sterilise pruning tools between cuts. Protect pruning wounds immediately.",
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": "Improve canopy airflow. Remove fallen leaves promptly.",
    "Grape___healthy": "Maintain canopy management and regular dormant pruning.",
    "Orange___Haunglongbing_(Citrus_greening)": "Use certified disease-free nursery stock. Control psyllid populations proactively.",
    "Peach___Bacterial_spot": "Plant in non-windy locations. Use resistant varieties.",
    "Peach___healthy": "Apply dormant oil sprays and maintain tree vigour.",
    "Pepper,_bell___Bacterial_spot": "Use certified disease-free transplants. Avoid overhead irrigation.",
    "Pepper,_bell___healthy": "Rotate crops and maintain good drainage.",
    "Potato___Early_blight": "Rotate crops. Use certified seed potatoes. Maintain plant nutrition.",
    "Potato___Late_blight": "Use certified disease-free seed. Apply protectant fungicides in wet weather.",
    "Potato___healthy": "Monitor fields regularly, especially in wet/cool conditions.",
    "Raspberry___healthy": "Prune old canes annually. Maintain good air circulation.",
    "Soybean___healthy": "Rotate crops. Scout fields regularly for early pest and disease detection.",
    "Squash___Powdery_mildew": "Space plants well. Use resistant varieties. Avoid overhead watering.",
    "Strawberry___Leaf_scorch": "Use certified planting material. Remove and destroy old leaves after harvest.",
    "Strawberry___healthy": "Maintain straw mulch. Renovate beds after harvest.",
    "Tomato___Bacterial_spot": "Use disease-free transplants. Practice 2-year crop rotation.",
    "Tomato___Early_blight": "Rotate crops. Stake plants for airflow. Mulch to prevent soil splash.",
    "Tomato___Late_blight": "Avoid overhead irrigation. Apply protectant fungicides in cool, wet weather.",
    "Tomato___Leaf_Mold": "Reduce humidity. Use resistant varieties in greenhouse settings.",
    "Tomato___Septoria_leaf_spot": "Rotate crops. Remove infected plant debris. Stake plants for airflow.",
    "Tomato___Spider_mites Two-spotted_spider_mite": "Maintain plant hydration. Avoid dusty conditions which promote mite populations.",
    "Tomato___Target_Spot": "Rotate crops. Maintain plant spacing. Remove crop debris after harvest.",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": "Control whitefly populations. Use reflective mulches. Plant resistant varieties.",
    "Tomato___Tomato_mosaic_virus": "Use certified virus-free seed. Wash hands before handling plants.",
    "Tomato___healthy": "Continue monitoring and maintain current agronomic practices.",
}


def get_disease_info(class_name: str) -> dict:
    """Return description, treatment list, and prevention string for a class."""
    return {
        "description": DISEASE_DESCRIPTIONS.get(class_name, "No description available."),
        "treatment": TREATMENT_PLANS.get(class_name, ["Isolate the plant.", "Consult local agricultural extension."]),
        "prevention": PREVENTION_TIPS.get(class_name, "Consult local agricultural extension for tailored advice."),
    }
