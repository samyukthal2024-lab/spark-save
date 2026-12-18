import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="VoltWise: Easy Energy Helper", page_icon="⚡", layout="centered")

LANGS = {
    "English": {
        "title": "⚡ VoltWise: Current Bill & Solar Helper",
        "sub": "Simple electricity bill checker, saving tips & solar guide for every home",
        "tabs": ["📟 Meter Check", "🏠 My Home", "💰 Bill & Charts", "💡 Save Money", "☀️ Solar"],
        "meter_hdr": "📟 Check Bill From Your Meter",
        "prev_lbl": "Last Month Meter Number",
        "curr_lbl": "Today's Meter Number",
        "days_lbl": "Days since last bill",
        "free_tog": "Apply 200-Unit Free Electricity Scheme",
        "home_hdr": "🏠 Tap Your House Size",
        "b1": "🏠 Small (1 BHK)",
        "b2": "🏡 Medium (2 BHK)",
        "b3": "🏢 Big (3 BHK + AC)",
        "add_exp": "➕ Or Add Items One by One",
        "pick_item": "Pick Item",
        "qty_lbl": "How Many?",
        "hrs_lbl": "Hours Per Day",
        "stdby_lbl": "Plug switch stays ON all day?",
        "add_btn": "✅ Add to My House",
        "clr_btn": "🗑️ Clear All",
        "free_msg": "FREE! Your bill is ₹0 because you used under 200 units.",
        "pay_msg": "Estimated Bill: ₹{bill} for {units} units.",
    },
    "ಕನ್ನಡ (Kannada)": {
        "title": "⚡ ವೋಲ್ಟ್‌ವೈಸ್: ಸುಲಭ ಕರೆಂಟ್ ಬಿಲ್ ಮತ್ತು ಸೋಲಾರ್",
        "sub": "ಪ್ರತಿ ಮನೆಗೆ ಸುಲಭವಾದ ಕರೆಂಟ್ ಬಿಲ್ ಮತ್ತು ಉಳಿತಾಯದ ಮಾಹಿತಿ",
        "tabs": ["📟 ಮೀಟರ್", "🏠 ನನ್ನ ಮನೆ", "💰 ಬಿಲ್", "💡 ಉಳಿತಾಯ", "☀️ ಸೋಲಾರ್"],
        "meter_hdr": "📟 ಮೀಟರ್ ನೋಡಿ ಬಿಲ್ ತಿಳಿಯಿರಿ",
        "prev_lbl": "ಹಳೆಯ ಮೀಟರ್ ನಂಬರ್",
        "curr_lbl": "ಇಂದಿನ ಮೀಟರ್ ನಂಬರ್",
        "days_lbl": "ಕಳೆದ ಬಿಲ್‌ನಿಂದ ದಿನಗಳು",
        "free_tog": "200 ಯೂನಿಟ್ ಉಚಿತ ಯೋಜನೆ (ಗೃಹ ಜ್ಯೋತಿ)",
        "home_hdr": "🏠 ನಿಮ್ಮ ಮನೆಯ ಅಳತೆ ಒತ್ತಿರಿ",
        "b1": "🏠 ಚಿಕ್ಕ ಮನೆ (1 BHK)",
        "b2": "🏡 ಮಧ್ಯಮ ಮನೆ (2 BHK)",
        "b3": "🏢 ದೊಡ್ಡ ಮನೆ (3 BHK)",
        "add_exp": "➕ ವಸ್ತುಗಳನ್ನು ಒಂದೊಂದಾಗಿ ಸೇರಿಸಿ",
        "pick_item": "ವಸ್ತು ಆಯ್ಕೆಮಾಡಿ",
        "qty_lbl": "ಎಷ್ಟು ಇವೆ?",
        "hrs_lbl": "ದಿನಕ್ಕೆ ಎಷ್ಟು ಗಂಟೆ?",
        "stdby_lbl": "ಸ್ವಿಚ್ ದಿನವಿಡೀ ಆನ್ ಇರುತ್ತದೆಯೇ?",
        "add_btn": "✅ ಮನೆಗೆ ಸೇರಿಸಿ",
        "clr_btn": "🗑️ ಎಲ್ಲಾ ಅಳಿಸಿ",
        "free_msg": "ಉಚಿತ! 200 ಯೂನಿಟ್ ಒಳಗೆ ಇರುವುದರಿಂದ ನಿಮ್ಮ ಬಿಲ್ ₹0.",
        "pay_msg": "{units} ಯೂನಿಟ್‌ಗಳಿಗೆ ಅಂದಾಜು ಬಿಲ್: ₹{bill}.",
    },
    "हिन्दी (Hindi)": {
        "title": "⚡ वोल्टवाइज: आसान बिजली बिल और सोलर गाइड",
        "sub": "हर घर के लिए बिजली बिल जांचने और पैसे बचाने का आसान ऐप",
        "tabs": ["📟 मीटर जांच", "🏠 मेरा घर", "💰 बिजली बिल", "💡 बचत टिप्स", "☀️ सोलर"],
        "meter_hdr": "📟 मीटर नंबर से बिल जांचें",
        "prev_lbl": "पिछले महीने का मीटर नंबर",
        "curr_lbl": "आज का मीटर नंबर",
        "days_lbl": "पिछले बिल के बाद के दिन",
        "free_tog": "200 यूनिट मुफ्त बिजली योजना लागू करें",
        "home_hdr": "🏠 अपने घर का आकार चुनें",
        "b1": "🏠 छोटा घर (1 BHK)",
        "b2": "🏡 मध्यम घर (2 BHK)",
        "b3": "🏢 बड़ा घर (3 BHK)",
        "add_exp": "➕ या एक-एक सामान जोड़ें",
        "pick_item": "उपकरण चुनें",
        "qty_lbl": "कितने हैं?",
        "hrs_lbl": "रोज़ कितने घंटे चलते हैं?",
        "stdby_lbl": "क्या प्लग स्विच पूरा दिन चालू रहता है?",
        "add_btn": "✅ घर में जोड़ें",
        "clr_btn": "🗑️ सब साफ करें",
        "free_msg": "मुफ्त! 200 यूनिट से कम उपयोग के कारण आपका बिल ₹0 है।",
        "pay_msg": "{units} यूनिट के लिए अनुमानित बिल: ₹{bill}।",
    },
    "தமிழ் (Tamil)": {
        "title": "⚡ வோல்ட்வைஸ்: எளிய மின் கட்டணம் & சோலார்",
        "sub": "ஒவ்வொரு வீட்டிற்கும் எளிய மின்சார பில் மற்றும் சேமிப்பு வழிகாட்டி",
        "tabs": ["📟 மீட்டர்", "🏠 என் வீடு", "💰 பில்", "💡 சேமிப்பு", "☀️ சோலார்"],
        "meter_hdr": "📟 மீட்டர் அளவை வைத்து பில் பார்க்கவும்",
        "prev_lbl": "கடந்த மாத மீட்டர் எண்",
        "curr_lbl": "இன்றைய மீட்டர் எண்",
        "days_lbl": "கடந்த பில்லுக்குப் பிறகு நாட்கள்",
        "free_tog": "200 யூனிட் இலவச மின்சாரத் திட்டம்",
        "home_hdr": "🏠 உங்கள் வீட்டின் அளவைத் தட்டவும்",
        "b1": "🏠 சிறிய வீடு (1 BHK)",
        "b2": "🏡 நடுத்தர வீடு (2 BHK)",
        "b3": "🏢 பெரிய வீடு (3 BHK)",
        "add_exp": "➕ பொருட்களை ஒவ்வொன்றாகச் சேர்க்கவும்",
        "pick_item": "சாதனத்தைத் தேர்ந்தெடுக்கவும்",
        "qty_lbl": "எத்தனை உள்ளன?",
        "hrs_lbl": "ஒரு நாளைக்கு எத்தனை மணி நேரம்?",
        "stdby_lbl": "சுவிட்ச் நாள் முழுவதும் ஆன்-இல் உள்ளதா?",
        "add_btn": "✅ வீட்டில் சேர்க்கவும்",
        "clr_btn": "🗑️ அனைத்தையும் அழி",
        "free_msg": "இலவசம்! 200 யூனிட்டுக்கு குறைவாக உள்ளதால் உங்கள் பில் ₹0.",
        "pay_msg": "{units} யூனிட்டுகளுக்கு மதிப்பிடப்பட்ட பில்: ₹{bill}.",
    },
    "తెలుగు (Telugu)": {
        "title": "⚡ వోల్ట్‌వైజ్: సులభమైన కరెంట్ బిల్లు & సోలార్",
        "sub": "ప్రతి ఇంటికి సులభమైన కరెంట్ బిల్లు మరియు పొదుపు చిట్కాలు",
        "tabs": ["📟 మీటర్", "🏠 నా ఇల్లు", "💰 బిల్లు", "💡 పొదుపు", "☀️ సోలార్"],
        "meter_hdr": "📟 మీటర్ రీడింగ్ ద్వారా బిల్లు చూడండి",
        "prev_lbl": "గత నెల మీటర్ నంబర్",
        "curr_lbl": "ఈరోజు మీటర్ నంబర్",
        "days_lbl": "గత బిల్లు నుండి రోజులు",
        "free_tog": "200 యూనిట్ల ఉచిత విద్యుత్ పథకం",
        "home_hdr": "🏠 మీ ఇంటి పరిమాణాన్ని ఎంచుకోండి",
        "b1": "🏠 చిన్న ఇల్లు (1 BHK)",
        "b2": "🏡 మధ్యస్థ ఇల్లు (2 BHK)",
        "b3": "🏢 పెద్ద ఇల్లు (3 BHK)",
        "add_exp": "➕ వస్తువులను ఒక్కొక్కటిగా జోడించండి",
        "pick_item": "పరికరాన్ని ఎంచుకోండి",
        "qty_lbl": "ఎన్ని ఉన్నాయి?",
        "hrs_lbl": "రోజుకు ఎన్ని గంటలు?",
        "stdby_lbl": "స్విచ్ రోజంతా ఆన్‌లో ఉంటుందా?",
        "add_btn": "✅ ఇంటికి జోడించండి",
        "clr_btn": "🗑️ అన్నీ క్లియర్ చేయండి",
        "free_msg": "ఉచితం! 200 యూనిట్ల లోపు వాడినందున మీ బిల్లు ₹0.",
        "pay_msg": "{units} యూనిట్లకు అంచనా బిల్లు: ₹{bill}.",
    },
    "മലയാളം (Malayalam)": {
        "title": "⚡ വോൾട്ട്‌വൈസ്: ലളിതമായ കറന്റ് ബിൽ & സോളാർ",
        "sub": "എല്ലാ വീടുകൾക്കും ലളിതമായ വൈദ്യുതി ബിൽ പരിശോധനയും ലാഭിക്കാനുള്ള വഴികളും",
        "tabs": ["📟 മീറ്റർ", "🏠 എന്റെ വീട്", "💰 ബിൽ", "💡 ലാഭിക്കാം", "☀️ സോളാർ"],
        "meter_hdr": "📟 മീറ്റർ റീഡിംഗ് നോക്കി ബിൽ അറിയുക",
        "prev_lbl": "കഴിഞ്ഞ മാസത്തെ മീറ്റർ നമ്പർ",
        "curr_lbl": "ഇന്നത്തെ മീറ്റർ നമ്പർ",
        "days_lbl": "കഴിഞ്ഞ ബില്ലിന് ശേഷമുള്ള ദിവസങ്ങൾ",
        "free_tog": "200 യൂണിറ്റ് സൗജന്യ വൈദ്യുതി പദ്ധതി",
        "home_hdr": "🏠 വീടിന്റെ വലുപ്പം തിരഞ്ഞെടുക്കുക",
        "b1": "🏠 ചെറിയ വീട് (1 BHK)",
        "b2": "🏡 ഇടത്തരം വീട് (2 BHK)",
        "b3": "🏢 വലിയ വീട് (3 BHK)",
        "add_exp": "➕ ഉപകരണങ്ങൾ ഓരോന്നായി ചേർക്കുക",
        "pick_item": "ഉപകരണം തിരഞ്ഞെടുക്കുക",
        "qty_lbl": "എത്ര എണ്ണം?",
        "hrs_lbl": "ദിവസം എത്ര മണിക്കൂർ?",
        "stdby_lbl": "സ്വിച്ച് ദിവസം മുഴുവൻ ഓൺ ആണോ?",
        "add_btn": "✅ വീട്ടിലേക്ക് ചേർക്കുക",
        "clr_btn": "🗑️ എല്ലാം മായ്ക്കുക",
        "free_msg": "സൗജന്യം! 200 യൂണിറ്റിൽ താഴെയായതിനാൽ നിങ്ങളുടെ ബിൽ ₹0.",
        "pay_msg": "{units} യൂണിറ്റിന് ഏകദേശ ബിൽ: ₹{bill}.",
    },
    "मराठी (Marathi)": {
        "title": "⚡ व्होल्टवाईज: सोपे वीज बिल आणि सोलर मार्गदर्शक",
        "sub": "प्रत्येक घरासाठी वीज बिल तपासणे आणि पैसे वाचवण्याचे सोपे उपाय",
        "tabs": ["📟 मीटर", "🏠 माझे घर", "💰 वीज बिल", "💡 बचत टिप्स", "☀️ सोलर"],
        "meter_hdr": "📟 मीटर नंबरवरून बिल तपासा",
        "prev_lbl": "मागील महिन्याचा मीटर नंबर",
        "curr_lbl": "आजचा मीटर नंबर",
        "days_lbl": "मागील बिलापासूनचे दिवस",
        "free_tog": "200 युनिट मोफत वीज योजना लागू करा",
        "home_hdr": "🏠 तुमच्या घराचा आकार निवडा",
        "b1": "🏠 लहान घर (1 BHK)",
        "b2": "🏡 मध्यम घर (2 BHK)",
        "b3": "🏢 मोठे घर (3 BHK)",
        "add_exp": "➕ किंवा एक-एक वस्तू जोडा",
        "pick_item": "उपकरण निवडा",
        "qty_lbl": "किती आहेत?",
        "hrs_lbl": "दररोज किती तास चालतात?",
        "stdby_lbl": "प्लग स्विच दिवसभर चालू राहतो का?",
        "add_btn": "✅ घरात जोडा",
        "clr_btn": "🗑️ सर्व साफ करा",
        "free_msg": "मोफत! 200 युनिटपेक्षा कमी वापरामुळे तुमचे बिल ₹0 आहे.",
        "pay_msg": "{units} युनिटसाठी अंदाजे वीज बिल: ₹{bill}.",
    }
}

selected_lang = st.selectbox("🌐 Language / ಭಾಷೆ / भाषा / மொழி / భాష", list(LANGS.keys()))
T = LANGS[selected_lang]

st.title(T["title"])
st.caption(T["sub"])

APPLIANCES = {
    "❄️ AC (1.5 Ton Split)": 1500,
    "🚿 Geyser / Water Heater": 2000,
    "🧊 Fridge / Refrigerator": 150,
    "🌀 Ceiling Fan": 75,
    "📺 LED TV": 85,
    "🧺 Washing Machine": 500,
    "💡 LED Lights (5 Bulbs)": 45,
    "📶 Wi-Fi Router": 12,
    "🔌 Other Item": 100,
}

if "devices" not in st.session_state:
    st.session_state.devices = []

def calculate_bill(units, apply_subsidy=False):
    fixed_charge = 110.0
    if apply_subsidy and units <= 200:
        return 0.0, 0.0, fixed_charge
    if units <= 100:
        energy_cost = units * 4.75
    elif units <= 200:
        energy_cost = (100 * 4.75) + (units - 100) * 6.50
    else:
        energy_cost = (100 * 4.75) + (100 * 6.50) + (units - 200) * 8.00
    tax = energy_cost * 0.09
    total = energy_cost + fixed_charge + tax
    return round(total, 2), round(energy_cost, 2), round(tax + fixed_charge, 2)

tab1, tab2, tab3, tab4, tab5 = st.tabs(T["tabs"])

with tab1:
    st.subheader(T["meter_hdr"])
    c1, c2 = st.columns(2)
    prev_read = c1.number_input(T["prev_lbl"], min_value=0.0, value=1200.0, step=1.0)
    curr_read = c2.number_input(T["curr_lbl"], min_value=0.0, value=1385.0, step=1.0)
    days_passed = st.slider(T["days_lbl"], 1, 35, 25)
    meter_subsidy = st.toggle(T["free_tog"], value=True, key="meter_sub")
    if curr_read < prev_read:
        st.error("⚠️ Today's meter number cannot be smaller than last month's number!")
    else:
        used_units = round(curr_read - prev_read, 2)
        projected_units = round((used_units / days_passed) * 30, 1)
        curr_bill, _, _ = calculate_bill(used_units, meter_subsidy)
        proj_bill, _, _ = calculate_bill(projected_units, meter_subsidy)
        
