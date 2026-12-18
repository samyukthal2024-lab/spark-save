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
        m1, m2, m3 = st.columns(3)
        m1.metric("Units Used", f"{used_units:.0f}")
        m2.metric("Bill Today", f"₹{curr_bill:,.0f}")
        m3.metric("30-Day Est.", f"₹{proj_bill:,.0f}", f"{projected_units:.0f} Units", delta_color="off")
        if meter_subsidy and used_units <= 200:
            st.success(f"🟢 {T['free_msg']} ({200 - used_units:.0f} free units left)")
        else:
            st.error(f"🔴 {T['pay_msg'].format(bill=f'{curr_bill:,.0f}', units=f'{used_units:.0f}')}")

with tab2:
    st.subheader(T["home_hdr"])
    q1, q2, q3 = st.columns(3)
    if q1.button(T["b1"], use_container_width=True):
        st.session_state.devices = [
            {"Room": "Hall", "Appliance": "🌀 Ceiling Fan", "Watts": 75, "Qty": 2, "Hours/Day": 10.0, "Active kWh": 45.0, "Phantom kWh": 0.0, "Total kWh": 45.0},
            {"Room": "Kitchen", "Appliance": "🧊 Fridge / Refrigerator", "Watts": 110, "Qty": 1, "Hours/Day": 12.0, "Active kWh": 39.6, "Phantom kWh": 1.98, "Total kWh": 41.58},
            {"Room": "Hall", "Appliance": "💡 LED Lights (5 Bulbs)", "Watts": 45, "Qty": 1, "Hours/Day": 6.0, "Active kWh": 8.1, "Phantom kWh": 0.0, "Total kWh": 8.1},
            {"Room": "Hall", "Appliance": "📺 LED TV", "Watts": 85, "Qty": 1, "Hours/Day": 4.0, "Active kWh": 10.2, "Phantom kWh": 2.55, "Total kWh": 12.75},
        ]
        st.rerun()
    if q2.button(T["b2"], use_container_width=True):
        st.session_state.devices = [
            {"Room": "Bedroom", "Appliance": "❄️ AC (1.5 Ton Split)", "Watts": 1100, "Qty": 1, "Hours/Day": 5.0, "Active kWh": 165.0, "Phantom kWh": 0.0, "Total kWh": 165.0},
            {"Room": "Kitchen", "Appliance": "🧊 Fridge / Refrigerator", "Watts": 110, "Qty": 1, "Hours/Day": 12.0, "Active kWh": 39.6, "Phantom kWh": 1.98, "Total kWh": 41.58},
            {"Room": "Bathroom", "Appliance": "🚿 Geyser / Water Heater", "Watts": 2000, "Qty": 1, "Hours/Day": 0.5, "Active kWh": 30.0, "Phantom kWh": 0.0, "Total kWh": 30.0},
            {"Room": "Hall", "Appliance": "🌀 Ceiling Fan", "Watts": 75, "Qty": 3, "Hours/Day": 10.0, "Active kWh": 67.5, "Phantom kWh": 0.0, "Total kWh": 67.5},
            {"Room": "Hall", "Appliance": "📺 LED TV", "Watts": 85, "Qty": 1, "Hours/Day": 4.0, "Active kWh": 10.2, "Phantom kWh": 2.55, "Total kWh": 12.75},
        ]
        st.rerun()
    if q3.button(T["b3"], use_container_width=True):
        st.session_state.devices = [
            {"Room": "Bedroom", "Appliance": "❄️ AC (1.5 Ton Split)", "Watts": 1600, "Qty": 2, "Hours/Day": 6.0, "Active kWh": 576.0, "Phantom kWh": 0.0, "Total kWh": 576.0},
            {"Room": "Kitchen", "Appliance": "🧊 Fridge / Refrigerator", "Watts": 220, "Qty": 1, "Hours/Day": 12.0, "Active kWh": 79.2, "Phantom kWh": 3.96, "Total kWh": 83.16},
            {"Room": "Bathroom", "Appliance": "🚿 Geyser / Water Heater", "Watts": 2000, "Qty": 2, "Hours/Day": 0.5, "Active kWh": 60.0, "Phantom kWh": 0.0, "Total kWh": 60.0},
            {"Room": "Hall", "Appliance": "🌀 Ceiling Fan", "Watts": 75, "Qty": 4, "Hours/Day": 10.0, "Active kWh": 90.0, "Phantom kWh": 0.0, "Total kWh": 90.0},
            {"Room": "Kitchen", "Appliance": "🧺 Washing Machine", "Watts": 500, "Qty": 1, "Hours/Day": 1.0, "Active kWh": 15.0, "Phantom kWh": 0.0, "Total kWh": 15.0},
        ]
        st.rerun()
    st.divider()
    with st.expander(T["add_exp"], expanded=True):
        preset = st.selectbox(T["pick_item"], list(APPLIANCES.keys()))
        c1, c2 = st.columns(2)
        qty = c1.number_input(T["qty_lbl"], min_value=1, value=1)
        hours = c2.number_input(T["hrs_lbl"], min_value=0.5, max_value=24.0, value=4.0, step=0.5)
        standby = st.checkbox(T["stdby_lbl"])
        watts = APPLIANCES[preset]
        if st.button(T["add_btn"], type="primary", use_container_width=True):
            active_kwh = (watts * qty * hours * 30) / 1000
            standby_hours = max(0, 24 - hours)
            phantom_kwh = ((watts * 0.05) * qty * standby_hours * 30) / 1000 if standby else 0.0
            total_device_kwh = round(active_kwh + phantom_kwh, 2)
            st.session_state.devices.append({
                "Room": "Home", "Appliance": preset, "Watts": watts, "Qty": qty,
                "Hours/Day": hours, "Active kWh": round(active_kwh, 2),
                "Phantom kWh": round(phantom_kwh, 2), "Total kWh": total_device_kwh
            })
            st.success(f"Added {preset}!")
    if st.session_state.devices:
        df_preview = pd.DataFrame(st.session_state.devices)
        st.dataframe(df_preview[["Appliance", "Qty", "Hours/Day", "Total kWh"]], use_container_width=True, hide_index=True)
        if st.button(T["clr_btn"], use_container_width=True):
            st.session_state.devices = []
            st.rerun()

with tab3:
    if not st.session_state.devices:
        st.info("👈 Tap your house size in the second tab first!")
    else:
        df = pd.DataFrame(st.session_state.devices)
        total_kwh = df["Total kWh"].sum()
        phantom_total = df["Phantom kWh"].sum()
        subsidy_on = st.toggle(T["free_tog"], value=True, key="bill_sub")
        total_bill, energy_cost, taxes = calculate_bill(total_kwh, subsidy_on)
        if subsidy_on and total_kwh <= 200:
            st.success(f"🟢 {T['free_msg']}")
        else:
            st.error(f"🔴 {T['pay_msg'].format(bill=f'{total_bill:,.0f}', units=f'{total_kwh:.0f}')}")
        m1, m2, m3 = st.columns(3)
        m1.metric("Total Units", f"{total_kwh:.0f}")
        m2.metric("Money to Pay", f"₹{total_bill:,.0f}")
        m3.metric("Switch-ON Waste", f"{phantom_total:.0f} Units")
        fig_pie = px.pie(df, values="Total kWh", names="Appliance", hole=0.45, title="Which Item Uses Most Power?")
        st.plotly_chart(fig_pie, use_container_width=True)

with tab4:
    if not st.session_state.devices:
        st.info("👈 Add your house items in the second tab to see saving tips!")
    else:
        df = pd.DataFrame(st.session_state.devices)
        total_kwh = df["Total kWh"].sum()
        phantom_total = df["Phantom kWh"].sum()
        base_bill, _, _ = calculate_bill(total_kwh, False)
        top_row = df.loc[df["Total kWh"].idxmax()]
        st.error(f"🔥 **Biggest Power User:** **{top_row['Appliance']}** ({top_row['Total kWh']:.0f} units/month)")
        if 200 < total_kwh <= 250:
            gap = total_kwh - 200
            st.success(f"🎁 **₹0 Free Bill Tip:** Cut just **{gap:.0f} units** this month to drop your **₹{base_bill:,.0f}** bill down to **₹0**!")
        for _, row in df.iterrows():
            app_lower = row["Appliance"].lower()
            if "ac" in app_lower:
                save_ac = (row["Watts"] * row["Qty"] * 1.0 * 30) / 1000
                st.info(f"❄️ **AC Tip:** Set AC to **24°C** and switch off 1 hour early to save **₹{save_ac*8:,.0f}/month**.")
            elif "geyser" in app_lower:
                save_geyser = row["Total kWh"] * 0.30
                st.info(f"🚿 **Geyser Tip:** Switch off geyser right after bath to save **₹{save_geyser*8:,.0f}/month**.")
            elif "fan" in app_lower:
                bldc_save = ((row["Watts"] - 28) * row["Qty"] * row["Hours/Day"] * 30) / 1000
                if bldc_save > 5:
                    st.info(f"🌀 **Fan Tip:** 5-Star BLDC fans use half the power and save **₹{bldc_save*7.5:,.0f}/month**.")
        if phantom_total > 0:
            st.warning(f"🔌 **Turn Off Wall Switches:** Stops standby waste and saves **₹{phantom_total*7.5:,.0f}/month**.")
        st.divider()
        cut_pct = st.slider("Cut daily usage by (%)", 5, 50, 15, 5)
        new_bill, _, _ = calculate_bill(total_kwh * (1 - cut_pct / 100), False)
        saved_monthly = base_bill - new_bill
        c1, c2 = st.columns(2)
        c1.metric("New Monthly Bill", f"₹{new_bill:,.0f}", f"-₹{saved_monthly:,.0f}", delta_color="inverse")
        c2.metric("Yearly Savings", f"₹{saved_monthly * 12:,.0f}")

with tab5:
    if not st.session_state.devices:
        st.info("👈 Add your house items in the second tab to check solar!")
    else:
        df = pd.DataFrame(st.session_state.devices)
        total_kwh = df["Total kWh"].sum()
        base_bill, _, _ = calculate_bill(total_kwh, False)
        rec_kw = max(1.0, round(total_kwh / 120, 1))
        est_solar_cost = rec_kw * 55000
        solar_payback_yrs = round(est_solar_cost / (base_bill * 12), 1) if base_bill > 0 else 0
        s1, s2, s3 = st.columns(3)
        s1.metric("Solar Needed", f"{rec_kw} kW")
        s2.metric("Approx. Cost", f"₹{est_solar_cost:,.0f}")
        s3.metric("Free Power After", f"{solar_payback_yrs} Yrs")
        co2_kg = total_kwh * 0.82
        trees_needed = max(1, round(co2_kg / 1.8))
        st.info(f"🌳 **Nature Impact:** Saves **{trees_needed} trees** worth of pollution every month!")
        report_text = f"VOLTWISE REPORT\nUnits: {total_kwh:.0f}\nBill: Rs.{base_bill:,.0f}\nSolar: {rec_kw} kW\n\n" + df.to_string(index=False)
        st.download_button("📥 Download Report (.TXT)", report_text, "VoltWise_Report.txt", use_container_width=True)
                
