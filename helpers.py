# helpers.py - SparkSave Fast Batch Multi-Language Engine
from io import BytesIO
import streamlit as st
from gtts import gTTS
from deep_translator import GoogleTranslator

LANGUAGES = {
    "English": "en",
    "ಕನ್ನಡ (Kannada)": "kn",
    "हिन्दी (Hindi)": "hi",
    "தமிழ் (Tamil)": "ta",
    "తెలుగు (Telugu)": "te",
    "മലയാളം (Malayalam)": "ml",
    "मराठी (Marathi)": "mr",
    "বাংলা (Bengali)": "bn",
    "ગુજરાતી (Gujarati)": "gu",
    "ਪੰਜਾਬੀ (Punjabi)": "pa",
    "Español (Spanish)": "es",
    "Français (French)": "fr",
    "العربية (Arabic)": "ar"
}

@st.cache_data(show_spinner=False)
def tr(text, lang_code):
    if not text or lang_code == "en":
        return text
    try:
        return GoogleTranslator(source="en", target=lang_code).translate(text)
    except Exception:
        return text

@st.cache_data(show_spinner=False)
def preload_translations(texts_tuple, lang_code):
    if lang_code == "en":
        return {t: t for t in texts_tuple}
    try:
        joined = "\n|||\n".join(texts_tuple)
        translated_joined = GoogleTranslator(source="en", target=lang_code).translate(joined)
        parts = [p.strip() for p in translated_joined.split("|||")]
        if len(parts) == len(texts_tuple):
            return dict(zip(texts_tuple, parts))
    except Exception:
        pass
    return {t: tr(t, lang_code) for t in texts_tuple}

ROOMS = {
    "Bedroom": [
        {"name": "Ceiling Fan", "emoji": "🌀", "watts": 75, "hrs": 10, "tip": "Use regulator speed 3–4 instead of full speed at night to save 20%."},
        {"name": "Air Conditioner (AC)", "emoji": "❄️", "watts": 1500, "hrs": 4, "tip": "Set AC to 24°C instead of 18°C—every degree saves ~6% on your bill."},
        {"name": "Air Cooler", "emoji": "🌬️", "watts": 200, "hrs": 6, "tip": "Keep a window slightly open for fresh air so the motor works less."},
        {"name": "LED Tube / Bulb", "emoji": "💡", "watts": 18, "hrs": 6, "tip": "Switch off lights when leaving a room for more than 5 minutes."},
    ],
    "Kitchen": [
        {"name": "Fridge (24 Hours)", "emoji": "🧊", "watts": 150, "hrs": 10, "tip": "Keep fridge 6 inches away from the wall and avoid putting hot food inside."},
        {"name": "Mixer / Grinder", "emoji": "🌪️", "watts": 500, "hrs": 0.5, "tip": "Soak grains or dal before grinding to cut mixer run time in half."},
        {"name": "Microwave Oven", "emoji": "🍲", "watts": 1200, "hrs": 0.5, "tip": "Turn off the wall switch after heating—standby displays waste power."},
        {"name": "Induction / Kettle", "emoji": "☕", "watts": 1800, "hrs": 1, "tip": "Boil only the exact cups of water you need."},
    ],
    "Living Room": [
        {"name": "TV + Set-Top Box", "emoji": "📺", "watts": 110, "hrs": 5, "tip": "Turn off the main wall plug at night—red standby light eats power 24/7."},
        {"name": "Wi-Fi Router", "emoji": "📶", "watts": 12, "hrs": 24, "tip": "Very low cost, but switching off overnight saves ~₹150 a year."},
        {"name": "Phone / Laptop Chargers", "emoji": "🔌", "watts": 45, "hrs": 4, "tip": "Unplug chargers once full—plugged-in chargers still draw tiny power."},
    ],
    "Bathroom & Utility": [
        {"name": "Water Heater (Geyser)", "emoji": "🚿", "watts": 2000, "hrs": 1, "tip": "Turn off the geyser switch immediately after heating—biggest bill saver!"},
        {"name": "Washing Machine", "emoji": "🧺", "watts": 500, "hrs": 1, "tip": "Run full loads with cold water instead of hot wash to save huge power."},
        {"name": "Iron Box", "emoji": "👔", "watts": 1000, "hrs": 0.5, "tip": "Iron all clothes for the week in one go instead of heating daily."},
    ]
}

ROOM_EMOJIS = {
    "Bedroom": "🛏️",
    "Kitchen": "🍳",
    "Living Room": "🛋️",
    "Bathroom & Utility": "🚿"
}

AGE_MULTIPLIERS = {
    "Brand New (0–2 yrs)": 0.85,
    "Normal Age (3–6 yrs)": 1.0,
    "Old Appliance (7+ yrs)": 1.35
}

USE_MULTIPLIERS = {
    "Light Use": 0.6,
    "Normal Daily Use": 1.0,
    "Heavy Use": 1.5
}

UPGRADE_DB = {
    "Old Heavy Ceiling Fan -> New BLDC Fan": {"new_cost": 3200, "monthly_save": 180},
    "10-Year-Old Fridge -> New 5-Star Inverter Fridge": {"new_cost": 22000, "monthly_save": 420},
    "Old Non-Inverter AC -> 5-Star Inverter AC": {"new_cost": 36000, "monthly_save": 1100},
    "Old Tube Lights (x4) -> LED Battens (x4)": {"new_cost": 1000, "monthly_save": 140},
}

def calc_item(watts, base_hrs, qty, age_key, use_key):
    units = (watts * base_hrs * USE_MULTIPLIERS[use_key] * AGE_MULTIPLIERS[age_key] * qty * 30) / 1000.0
    cost = units * 6.5
    return round(units, 1), round(cost)

def get_badge(cost, lang_code):
    if cost >= 500:
        return "🔴 " + tr("High Bill Maker", lang_code)
    elif cost >= 150:
        return "🟡 " + tr("Medium User", lang_code)
    return "🟢 " + tr("Pocket Friendly", lang_code)

def reverse_bill_estimate(bill_amount):
    est_units = round(bill_amount / 6.5, 1)
    if bill_amount <= 800:
        profile = "Small Home (Fans, Lights, TV, Mixer)"
        biggest = "Ceiling Fans & TV (45% of your bill)"
        save_tip = "Switch off TV and set-top box at the wall plug and lower fan speed at night to save ~₹150/mo."
    elif bill_amount <= 2200:
        profile = "Medium Family Home (Fridge, Geyser, Washing Machine, Fans)"
        biggest = "Water Heater (Geyser) & Fridge (60% of your bill)"
        save_tip = "Cut Geyser time by 15 mins daily and check fridge rubber door seal to save ~₹400/mo."
    else:
        profile = "High-Usage Home (AC, Geyser, Old Fridge, Kitchen Appliances)"
        biggest = "Air Conditioner (AC) & Water Heater (70% of your bill)"
        save_tip = "Keep AC at 24°C with timer mode and turn off Geyser right after use to save ₹900+/mo."
    return est_units, profile, biggest, save_tip

def check_bill_shock(last_bill, this_bill, new_appliance, lang_code):
    if last_bill <= 0:
        return "ℹ️ " + tr("Enter last month's bill to check.", lang_code)
    diff = this_bill - last_bill
    pct = (diff / last_bill) * 100
    if pct <= 12:
        msg = f"Normal Bill: Your bill changed by ₹{diff} ({pct:.0f}%), which is normal."
        return "🟢 " + tr(msg, lang_code)
    elif new_appliance:
        msg = f"Expected Jump (+₹{diff}): Your bill rose {pct:.0f}%, likely due to your new appliance or guests."
        return "🟡 " + tr(msg, lang_code)
    else:
        msg = f"High Jump Alert (+₹{diff} / +{pct:.0f}%): Possible meter issue or hidden load! Turn off ALL switches at home for 10 mins—if the meter light still blinks fast, call your electricity board."
        return "🔴 " + tr(msg, lang_code)

def make_whatsapp_text(total_cost, total_units, items, lang_code):
    top = sorted(items, key=lambda x: x["cost"], reverse=True)[:3]
    header = tr("SparkSave — Home Electricity Check", lang_code)
    est_lbl = tr("Estimated Monthly Bill", lang_code)
    use_lbl = tr("Total Usage", lang_code)
    top_lbl = tr("Top 3 Bill Makers at Home", lang_code)
    lines = [
        f"⚡ *{header}*",
        f"💰 {est_lbl}: *₹{total_cost}*",
        f"📊 {use_lbl}: *{total_units} units*",
        "",
        f"🔥 *{top_lbl}:*"
    ]
    for i, it in enumerate(top, 1):
        iname = tr(it["name"], lang_code)
        lines.append(f"{i}. {it['emoji']} {iname} (x{it['qty']}) — ₹{it['cost']}/mo")
    if top:
        tip = tr(top[0]["tip"], lang_code)
        tip_lbl = tr("Best Tip", lang_code)
        lines.append(f"\n💡 *{tip_lbl}:* {tip}")
    return "\n".join(lines)

def generate_audio(text, lang_code):
    try:
        tts = gTTS(text=text, lang=lang_code)
    except Exception:
        tts = gTTS(text=text, lang="en")
    fp = BytesIO()
    tts.write_to_fp(fp)
    fp.seek(0)
    return fp
        
