import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="SparkSave", page_icon="⚡", layout="centered")

LANGS = {
    "English": {
        "sub": "No watts, no kWh, no confusion—just tap what you have at home!",
        "tabs": ["🏠 My Home Bill", "🔮 Know Only Bill?", "🔄 Old vs New", "📟 Meter", "☀️ Solar"],
        "t1_hdr": "🏠 Tap What You Have at Home",
        "b1": "🏠 Small (1 BHK)", "b2": "🏡 Medium (2 BHK)", "b3": "🏢 Big (3 BHK + AC)",
        "add_hdr": "➕ Or Add Item One by One",
        "pick": "Choose Item", "qty": "How Many?", "hrs": "Hours / Day",
        "stdby": "Switch stays ON all day?", "add": "✅ Add Item", "clr": "🗑️ Clear All",
        "free_tog": "Apply 200-Unit Free Scheme (Gruha Jyothi)",
        "free_ok": "🟢 FREE! Your bill is ₹0 (Under 200 units).",
        "pay_msg": "🔴 Estimated Bill: ₹{bill} (~{units} units)",
        "t2_hdr": "🔮 Tell Me Your Last Bill (No Appliance Selection Needed)",
        "t2_sub": "Don't want to select appliances? Just enter your last bill amount:",
        "bill_in": "Last Electricity Bill Amount (₹)",
        "est_u": "Estimated Units Used",
        "t3_hdr": "🔄 Old vs New 5-Star Appliance",
        "t4_hdr": "📟 Check From Meter Reading",
        "t5_hdr": "☀️ Rooftop Solar Helper",
    },
    "ಕನ್ನಡ (Kannada)": {
        "sub": "ವ್ಯಾಟ್ ಇಲ್ಲ, ಗೊಂದಲವಿಲ್ಲ—ನಿಮ್ಮ ಮನೆಯಲ್ಲಿರುವ ವಸ್ತುಗಳನ್ನು ಒತ್ತಿ ಸಾಕು!",
        "tabs": ["🏠 ಮನೆ ಬಿಲ್", "🔮 ಬಿಲ್ ಮಾತ್ರ ಗೊತ್ತೇ?", "🔄 ಹಳೆಯ vs ಹೊಸ", "📟 ಮೀಟರ್", "☀️ ಸೋಲಾರ್"],
        "t1_hdr": "🏠 ನಿಮ್ಮ ಮನೆಯಲ್ಲಿರುವ ವಸ್ತುಗಳನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "b1": "🏠 ಚಿಕ್ಕ ಮನೆ (1 BHK)", "b2": "🏡 ಮಧ್ಯಮ ಮನೆ (2 BHK)", "b3": "🏢 ದೊಡ್ಡ ಮನೆ (3 BHK)",
        "add_hdr": "➕ ಒಂದೊಂದಾಗಿ ಸೇರಿಸಿ",
        "pick": "ವಸ್ತು ಆಯ್ಕೆಮಾಡಿ", "qty": "ಎಷ್ಟು ಇವೆ?", "hrs": "ದಿನಕ್ಕೆ ಎಷ್ಟು ಗಂಟೆ?",
        "stdby": "ಸ್ವಿಚ್ ದಿನವಿಡೀ ಆನ್ ಇರುತ್ತದೆಯೇ?", "add": "✅ ಸೇರಿಸಿ", "clr": "🗑️ ಎಲ್ಲಾ ಅಳಿಸಿ",
        "free_tog": "200 ಯೂನಿಟ್ ಉಚಿತ ಯೋಜನೆ (ಗೃಹ ಜ್ಯೋತಿ)",
        "free_ok": "🟢 ಉಚಿತ! 200 ಯೂನಿಟ್ ಒಳಗೆ ಇರುವುದರಿಂದ ಬಿಲ್ ₹0.",
        "pay_msg": "🔴 ಅಂದಾಜು ಬಿಲ್: ₹{bill} (~{units} ಯೂನಿಟ್)",
        "t2_hdr": "🔮 ನಿಮ್ಮ ಕಳೆದ ತಿಂಗಳ ಬಿಲ್ ಹಣ ಹಾಕಿ ಸಾಕು",
        "t2_sub": "ವಸ್ತುಗಳನ್ನು ಆಯ್ಕೆ ಮಾಡುವ ಅಗತ್ಯವಿಲ್ಲ, ಕಳೆದ ಬಿಲ್ ಮೊತ್ತ ಹಾಕಿ:",
        "bill_in": "ಕಳೆದ ಕರೆಂಟ್ ಬಿಲ್ ಮೊತ್ತ (₹)",
        "est_u": "ಅಂದಾಜು ಬಳಸಿದ ಯೂನಿಟ್",
        "t3_hdr": "🔄 ಹಳೆಯ vs ಹೊಸ 5-ಸ್ಟಾರ್ ಉಪಕರಣ",
        "t4_hdr": "📟 ಮೀಟರ್ ರೀಡಿಂಗ್ ಮೂಲಕ ಬಿಲ್ ನೋಡಿ",
        "t5_hdr": "☀️ ಸೋಲಾರ್ ಮಾಹಿತಿ",
    },
    "हिन्दी (Hindi)": {
        "sub": "कोई तकनीकी झंझट नहीं—बस घर का सामान चुनें और बिल जानें!",
        "tabs": ["🏠 घर का बिल", "🔮 सिर्फ बिल पता है?", "🔄 पुराना vs नया", "📟 मीटर", "☀️ सोलर"],
        "t1_hdr": "🏠 अपने घर का सामान चुनें",
        "b1": "🏠 छोटा घर (1 BHK)", "b2": "🏡 मध्यम घर (2 BHK)", "b3": "🏢 बड़ा घर (3 BHK)",
        "add_hdr": "➕ एक-एक सामान जोड़ें",
        "pick": "सामान चुनें", "qty": "कितने हैं?", "hrs": "रोज़ कितने घंटे?",
        "stdby": "स्विच पूरा दिन चालू रहता है?", "add": "✅ जोड़ें", "clr": "🗑️ सब साफ करें",
        "free_tog": "200 यूनिट मुफ्त बिजली योजना",
        "free_ok": "🟢 मुफ्त! 200 यूनिट से कम होने पर बिल ₹0 है।",
        "pay_msg": "🔴 अनुमानित बिल: ₹{bill} (~{units} यूनिट)",
        "t2_hdr": "🔮 सिर्फ पिछला बिल बताएं (सामान चुनने की ज़रूरत नहीं)",
        "t2_sub": "बस पिछले महीने का बिजली बिल दर्ज करें:",
        "bill_in": "पिछला बिजली बिल (₹)",
        "est_u": "अनुमानित यूनिट",
        "t3_hdr": "🔄 पुराना vs नया 5-स्टार उपकरण",
        "t4_hdr": "📟 मीटर नंबर से बिल जांचें",
        "t5_hdr": "☀️ सोलर गाइड",
    },
    "தமிழ் (Tamil)": {
        "sub": "குழப்பம் இல்லை—வீட்டில் உள்ள பொருட்களைத் தட்டினால் போதும்!",
        "tabs": ["🏠 வீட்டு பில்", "🔮 பில் மட்டும் தெரியுமா?", "🔄 பழைய vs புதிய", "📟 மீட்டர்", "☀️ சோலார்"],
        "t1_hdr": "🏠 வீட்டில் உள்ள பொருட்களைத் தேர்ந்தெடுக்கவும்",
        "b1": "🏠 சிறிய வீடு (1 BHK)", "b2": "🏡 நடுத்தர வீடு (2 BHK)", "b3": "🏢 பெரிய வீடு (3 BHK)",
        "add_hdr": "➕ ஒவ்வொன்றாகச் சேர்க்கவும்",
        "pick": "பொருள்", "qty": "எத்தனை?", "hrs": "மணி நேரம் / நாள்",
        "stdby": "சுவிட்ச் நாள் முழுவதும் ஆன்?", "add": "✅ சேர்", "clr": "🗑️ அழி",
        "free_tog": "200 யூனிட் இலவச மின்சாரத் திட்டம்",
        "free_ok": "🟢 இலவசம்! 200 யூனிட்டுக்கு கீழ் உள்ளதால் பில் ₹0.",
        "pay_msg": "🔴 மதிப்பிடப்பட்ட பில்: ₹{bill} (~{units} யூனிட்)",
        "t2_hdr": "🔮 கடந்த மாத பில் தொகையை மட்டும் உள்ளிடவும்",
        "t2_sub": "பொருட்களைத் தேர்ந்தெடுக்க தேவையில்லை:",
        "bill_in": "கடந்த மின் கட்டணம் (₹)",
        "est_u": "மதிப்பிடப்பட்ட யூனிட்கள்",
        "t3_hdr": "🔄 பழைய vs புதிய 5-ஸ்டார் சாதனம்",
        "t4_hdr": "📟 மீட்டர் அளவு மூலம் பில்",
        "t5_hdr": "☀️ சோலார் வழிகாட்டி",
    },
    "తెలుగు (Telugu)": {
        "sub": "గందరగోళం లేదు—ఇంట్లో ఉన్న వస్తువులను ఎంచుకుంటే చాలు!",
        "tabs": ["🏠 ఇంటి బిల్లు", "🔮 బిల్లు మాత్రమే తెలుసా?", "🔄 పాత vs కొత్త", "📟 మీటర్", "☀️ సోలార్"],
        "t1_hdr": "🏠 మీ ఇంట్లో ఉన్న వస్తువులను ఎంచుకోండి",
        "b1": "🏠 చిన్న ఇల్లు (1 BHK)", "b2": "🏡 మధ్యస్థ ఇల్లు (2 BHK)", "b3": "🏢 పెద్ద ఇల్లు (3 BHK)",
        "add_hdr": "➕ ఒక్కొక్కటిగా జోడించండి",
        "pick": "వస్తువు", "qty": "ఎన్ని?", "hrs": "గంటలు / రోజు",
        "stdby": "స్విచ్ రోజంతా ఆన్‌లో ఉంటుందా?", "add": "✅ జోడించు", "clr": "🗑️ క్లియర్",
        "free_tog": "200 యూనిట్ల ఉచిత విద్యుత్ పథకం",
        "free_ok": "🟢 ఉచితం! 200 యూనిట్ల లోపు ఉన్నందున బిల్లు ₹0.",
        "pay_msg": "🔴 అంచనా బిల్లు: ₹{bill} (~{units} యూనిట్లు)",
        "t2_hdr": "🔮 మీ గత నెల బిల్లు మొత్తం మాత్రమే నమోదు చేయండి",
        "t2_sub": "వస్తువులను ఎంచుకోవాల్సిన అవసరం లేదు:",
        "bill_in": "గత కరెంట్ బిల్లు (₹)",
        "est_u": "అంచనా యూనిట్లు",
        "t3_hdr": "🔄 పాత vs కొత్త 5-స్టార్ పరికరం",
        "t4_hdr": "📟 మీటర్ రీడింగ్ ద్వారా బిల్లు",
        "t5_hdr": "☀️ సోలార్ గైడ్",
    },
    "മലയാളം (Malayalam)": {
        "sub": "ആശയക്കുഴപ്പമില്ല—വീട്ടിലുള്ള ഉപകരണങ്ങൾ തിരഞ്ഞെടുത്താൽ മതി!",
        "tabs": ["🏠 വീട്ടു ബിൽ", "🔮 ബിൽ മാത്രം അറിയാമോ?", "🔄 പഴയ vs പുതിയ", "📟 മീറ്റർ", "☀️ സോളാർ"],
        "t1_hdr": "🏠 വീട്ടിലുള്ള ഉപകരണങ്ങൾ തിരഞ്ഞെടുക്കുക",
        "b1": "🏠 ചെറിയ വീട് (1 BHK)", "b2": "🏡 ഇടത്തരം വീട് (2 BHK)", "b3": "🏢 വലിയ വീട് (3 BHK)",
        "add_hdr": "➕ ഓരോന്നായി ചേർക്കുക",
        "pick": "ഉപകരണം", "qty": "എണ്ണം", "hrs": "മണിക്കൂർ / ദിവസം",
        "stdby": "സ്വിച്ച് ദിവസം മുഴുവൻ ഓൺ?", "add": "✅ ചേർക്കുക", "clr": "🗑️ മായ്ക്കുക",
        "free_tog": "200 യൂണിറ്റ് സൗജന്യ വൈദ്യുതി പദ്ധതി",
        "free_ok": "🟢 സൗജന്യം! 200 യൂണിറ്റിൽ താഴെയായതിനാൽ ബിൽ ₹0.",
        "pay_msg": "🔴 ഏകദേശ ബിൽ: ₹{bill} (~{units} യൂണിറ്റ്)",
        "t2_hdr": "🔮 കഴിഞ്ഞ മാസത്തെ ബിൽ തുക മാത്രം നൽകുക",
        "t2_sub": "ഉപകരണങ്ങൾ തിരഞ്ഞെടുക്കേണ്ടതില്ല:",
        "bill_in": "കഴിഞ്ഞ കറന്റ് ബിൽ (₹)",
        "est_u": "ഏകദേശ യൂണിറ്റുകൾ",
        "t3_hdr": "🔄 പഴയ vs പുതിയ 5-സ്റ്റാർ ഉപകരണം",
        "t4_hdr": "📟 മീറ്റർ റീഡിംഗ് വഴി ബിൽ",
        "t5_hdr": "☀️ സോളാർ ഗൈഡ്",
    },
    "मराठी (Marathi)": {
        "sub": "गोंधळ नाही—फक्त घरातील वस्तू निवडा आणि बिल जाणून घ्या!",
        "tabs": ["🏠 घरचे बिल", "🔮 फक्त बिल माहित आहे?", "🔄 जुने vs नवीन", "📟 मीटर", "☀️ सोलर"],
        "t1_hdr": "🏠 तुमच्या घरातील वस्तू निवडा",
        "b1": "🏠 लहान घर (1 BHK)", "b2": "🏡 मध्यम घर (2 BHK)", "b3": "🏢 मोठे घर (3 BHK)",
        "add_hdr": "➕ एक-एक वस्तू जोडा",
        "pick": "वस्तू निवडा", "qty": "किती?", "hrs": "तास / दिवस",
        "stdby": "स्विच दिवसभर चालू राहतो?", "add": "✅ जोडा", "clr": "🗑️ साफ करा",
        "free_tog": "200 युनिट मोफत वीज योजना",
        "free_ok": "🟢 मोफत! 200 युनिटपेक्षा कमी असल्याने बिल ₹0.",
        "pay_msg": "🔴 अंदाजे बिल: ₹{bill} (~{units} युनिट)",
        "t2_hdr": "🔮 फक्त मागील बिल सांगा (वस्तू निवडण्याची गरज नाही)",
        "t2_sub": "मागील महिन्याचे वीज बिल टाका:",
        "bill_in": "मागील वीज बिल (₹)",
        "est_u": "अंदाजे युनिट",
        "t3_hdr": "🔄 जुने vs नवीन 5-स्टार उपकरण",
        "t4_hdr": "📟 मीटर नंबरवरून बिल",
        "t5_hdr": "☀️ सोलर मार्गदर्शक",
    }
}

st.title("⚡ SparkSave")
lang = st.selectbox("🌐 Language / ಭಾಷೆ / भाषा", list(LANGS.keys()))
T = LANGS[lang]
st.caption(T["sub"])

APPLIANCES = {
    "❄️ AC (1.5 Ton)": 1500, "🚿 Geyser": 2000, "🧊 Fridge": 150,
    "🌀 Ceiling Fan": 75, "📺 LED TV": 85, "🧺 Washing Machine": 500,
    "💡 LED Lights (5)": 45, "📶 Wi-Fi Router": 12
}

if "devices" not in st.session_state:
    st.session_state.devices = []

def calculate_bill(units, apply_subsidy=False):
    fixed = 110.0
    if apply_subsidy and units <= 200:
        return 0.0
    if units <= 100:
        cost = units * 4.75
    elif units <= 200:
        cost = (100 * 4.75) + (units - 100) * 6.50
    else:
        cost = (100 * 4.75) + (100 * 6.50) + (units - 200) * 8.00
    return round((cost + fixed) * 1.09, 2)

def estimate_units_from_bill(rupees):
    if rupees <= 120:
        return 0.0
    net = (rupees / 1.09) - 110.0
    if net <= 475:
        return round(net / 4.75, 1)
    elif net <= 1125:
        return round(100 + (net - 475) / 6.50, 1)
    return round(200 + (net - 1125) / 8.00, 1)
    tab1, tab2, tab3, tab4, tab5 = st.tabs(T["tabs"])

with tab1:
    st.subheader(T["t1_hdr"])
    q1, q2, q3 = st.columns(3)
    if q1.button(T["b1"], use_container_width=True):
        st.session_state.devices = [
            {"Item": "🌀 Ceiling Fan", "Watts": 75, "Qty": 2, "Hrs": 10.0, "Units": 45.0, "Waste": 0.0},
            {"Item": "🧊 Fridge", "Watts": 110, "Qty": 1, "Hrs": 12.0, "Units": 41.6, "Waste": 2.0},
            {"Item": "💡 LED Lights (5)", "Watts": 45, "Qty": 1, "Hrs": 6.0, "Units": 8.1, "Waste": 0.0},
            {"Item": "📺 LED TV", "Watts": 85, "Qty": 1, "Hrs": 4.0, "Units": 12.8, "Waste": 2.6},
        ]
        st.rerun()
    if q2.button(T["b2"], use_container_width=True):
        st.session_state.devices = [
            {"Item": "❄️ AC (1.5 Ton)", "Watts": 1100, "Qty": 1, "Hrs": 5.0, "Units": 165.0, "Waste": 0.0},
            {"Item": "🧊 Fridge", "Watts": 110, "Qty": 1, "Hrs": 12.0, "Units": 41.6, "Waste": 2.0},
            {"Item": "🚿 Geyser", "Watts": 2000, "Qty": 1, "Hrs": 0.5, "Units": 30.0, "Waste": 0.0},
            {"Item": "🌀 Ceiling Fan", "Watts": 75, "Qty": 3, "Hrs": 10.0, "Units": 67.5, "Waste": 0.0},
        ]
        st.rerun()
    if q3.button(T["b3"], use_container_width=True):
        st.session_state.devices = [
            {"Item": "❄️ AC (1.5 Ton)", "Watts": 1600, "Qty": 2, "Hrs": 6.0, "Units": 576.0, "Waste": 0.0},
            {"Item": "🧊 Fridge", "Watts": 220, "Qty": 1, "Hrs": 12.0, "Units": 83.2, "Waste": 4.0},
            {"Item": "🚿 Geyser", "Watts": 2000, "Qty": 2, "Hrs": 0.5, "Units": 60.0, "Waste": 0.0},
            {"Item": "🌀 Ceiling Fan", "Watts": 75, "Qty": 4, "Hrs": 10.0, "Units": 90.0, "Waste": 0.0},
        ]
        st.rerun()

    with st.expander(T["add_hdr"], expanded=False):
        pick = st.selectbox(T["pick"], list(APPLIANCES.keys()))
        c1, c2 = st.columns(2)
        qty = c1.number_input(T["qty"], min_value=1, value=1)
        hrs = c2.number_input(T["hrs"], min_value=0.5, max_value=24.0, value=4.0, step=0.5)
        stdby = st.checkbox(T["stdby"])
        if st.button(T["add"], type="primary", use_container_width=True):
            w = APPLIANCES[pick]
            act = (w * qty * hrs * 30) / 1000
            wst = ((w * 0.05) * qty * max(0, 24 - hrs) * 30) / 1000 if stdby else 0.0
            st.session_state.devices.append({"Item": pick, "Watts": w, "Qty": qty, "Hrs": hrs, "Units": round(act + wst, 1), "Waste": round(wst, 1)})
            st.rerun()

    if st.session_state.devices:
        df = pd.DataFrame(st.session_state.devices)
        tot_u = df["Units"].sum()
        tot_w = df["Waste"].sum()
        sub_on = st.toggle(T["free_tog"], value=True, key="s1")
        bill = calculate_bill(tot_u, sub_on)
        if sub_on and tot_u <= 200:
            st.success(T["free_ok"])
        else:
            st.error(T["pay_msg"].format(bill=f"{bill:,.0f}", units=f"{tot_u:.0f}"))
        st.dataframe(df[["Item", "Qty", "Hrs", "Units"]], use_container_width=True, hide_index=True)
        if tot_w > 0:
            st.warning(f"🔌 Switch-ON Waste: **{tot_w:.1f} units** (Save **₹{tot_w*7.5:,.0f}/mo** by turning off wall switches!)")
        fig = px.pie(df, values="Units", names="Item", hole=0.45)
        st.plotly_chart(fig, use_container_width=True)
        if st.button(T["clr"], use_container_width=True):
            st.session_state.devices = []
            st.rerun()

with tab2:
    st.subheader(T["t2_hdr"])
    st.write(T["t2_sub"])
    last_bill = st.number_input(T["bill_in"], min_value=0, value=1400, step=100)
    est_u = estimate_units_from_bill(last_bill)
    st.metric(T["est_u"], f"~{est_u} units")
    if 200 < est_u <= 250:
        st.success(f"🎁 **₹0 Free Bill Tip:** You are just **{est_u - 200:.0f} units** above 200! Cut 1 hr of AC/Geyser daily to drop your entire **₹{last_bill}** bill to **₹0**!")
    elif est_u > 250:
        st.info(f"💡 Cutting usage by **15%** saves **~₹{last_bill * 0.18:,.0f}/month** (**₹{last_bill * 0.18 * 12:,.0f}/year**).")
    st.info(f"☀️ **Solar Option:** A **{max(1.0, round(est_u / 120, 1))} kW** solar setup can wipe out this bill.")

with tab3:
    st.subheader(T["t3_hdr"])
    old_w = st.number_input("Old Item Power (Watts)", value=1600)
    new_w = st.number_input("New 5-Star Power (Watts)", value=1050)
    use_h = st.slider("Hours Used Per Day", 1.0, 24.0, 6.0)
    cost = st.number_input("New Item Price (₹)", value=35000, step=1000)
    save_m = max(0, ((old_w - new_w) * use_h * 30 / 1000) * 7.5)
    c1, c2 = st.columns(2)
    c1.metric("Monthly Savings", f"₹{save_m:,.0f}")
    c2.metric("Money Back In", f"{(cost / save_m):.0f} Months" if save_m > 0 else "N/A")

with tab4:
    st.subheader(T["t4_hdr"])
    c1, c2 = st.columns(2)
    p_r = c1.number_input("Old Meter Number", min_value=0.0, value=1200.0)
    c_r = c2.number_input("Today Meter Number", min_value=0.0, value=1385.0)
    sub_m = st.toggle(T["free_tog"], value=True, key="s2")
    if c_r >= p_r:
        u = c_r - p_r
        b = calculate_bill(u, sub_m)
        st.metric("Units Used", f"{u:.0f} units")
        st.metric("Bill Amount", f"₹{b:,.0f}")

with tab5:
    st.subheader(T["t5_hdr"])
    u_sol = pd.DataFrame(st.session_state.devices)["Units"].sum() if st.session_state.devices else estimate_units_from_bill(1400)
    kw = max(1.0, round(u_sol / 120, 1))
    scost = kw * 55000
    b_yr = calculate_bill(u_sol, False) * 12
    s1, s2, s3 = st.columns(3)
    s1.metric("Solar Size", f"{kw} kW")
    s2.metric("Est. Cost", f"₹{scost:,.0f}")
    s3.metric("Payback", f"{(scost / b_yr):.1f} Yrs" if b_yr > 0 else "N/A")
    st.info(f"🌳 Saves **{max(1, round((u_sol * 0.82) / 1.8))} trees** worth of CO₂ every month!")
    
