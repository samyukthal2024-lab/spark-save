import streamlit as st
from deep_translator import GoogleTranslator

KN_DICT = {
    "SparkSave: Home Electricity Doctor": "ಸ್ಪಾರ್ಕ್‌ಸೇವ್: ಮನೆ ವಿದ್ಯುತ್ ಡಾಕ್ಟರ್",
    "Select Language": "ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
    "Choose Home Type (1-Tap Preset)": "ಮನೆಯ ಪ್ರಕಾರವನ್ನು ಆರಿಸಿ (1-ಟ್ಯಾಪ್)",
    "1 BHK (Basic)": "1 BHK (ಸಾಮಾನ್ಯ)",
    "2 BHK (Family)": "2 BHK (ಕುಟುಂಬ)",
    "3 BHK + AC": "3 BHK + ಎಸಿ",
    "Custom": "ನನ್ನ ಆಯ್ಕೆ",
    "Season Mode": "ಋತುವಿನ ಆಯ್ಕೆ",
    "Normal": "ಸಾಮಾನ್ಯ",
    "Summer (+AC/Fan)": "ಬೇಸಿಗೆ (+ಎಸಿ/ಫ್ಯಾನ್)",
    "Winter/Monsoon (+Geyser)": "ಚಳಿಗಾಲ/ಮಳೆಗಾಲ (+ಗೀಸರ್)",
    "Estimated Monthly Bill": "ಅಂದಾಜು ಮಾಸಿಕ ಬಿಲ್",
    "Total Usage": "ಒಟ್ಟು ಬಳಕೆ",
    "Gruha Jyothi Status": "ಗೃಹ ಜ್ಯೋತಿ ಸ್ಥಿತಿ",
    "FREE BILL (Under 200 Units!)": "ಉಚಿತ ಬಿಲ್ (200 ಯೂನಿಟ್ ಒಳಗೆ!)",
    "Above 200 Units - Standard Tariff Applies": "200 ಯೂನಿಟ್‌ಗಿಂತ ಹೆಚ್ಚು - ಸಾಮಾನ್ಯ ದರ ಅನ್ವಯಿಸುತ್ತದೆ",
    "Units away from losing Free Electricity": "ಉಚಿತ ವಿದ್ಯುತ್ ಕಳೆದುಕೊಳ್ಳಲು ಬಾಕಿ ಇರುವ ಯೂನಿಟ್‌ಗಳು",
    "Room-by-Room Bill Breakdown": "ಕೋಣೆವಾರು ಬಿಲ್ ವಿವರ",
    "Living Room": "ಹಾಲ್ (ಲಿವಿಂಗ್ ರೂಮ್)",
    "Bedroom": "ಮಲಗುವ ಕೋಣೆ",
    "Kitchen": "ಅಡುಗೆ ಮನೆ",
    "Bathroom": "ಸ್ನಾನಗೃಹ",
    "Top 3 Bill Makers at Home": "ಮನೆಯಲ್ಲಿ ಹೆಚ್ಚು ಬಿಲ್ ತರುವ 3 ಉಪಕರಣಗಳು",
    "Best Tip": "ಉತ್ತಮ ಸಲಹೆ",
    "Add or Adjust Appliances": "ಉಪಕರಣಗಳನ್ನು ಸೇರಿಸಿ ಅಥವಾ ಬದಲಾಯಿಸಿ",
    "Daily Hours": "ದಿನದ ಗಂಟೆಗಳು",
    "Quantity": "ಸಂಖ್ಯೆ",
    "Add Custom Appliance": "ಹೊಸ ಉಪಕರಣ ಸೇರಿಸಿ",
    "Appliance Name": "ಉಪಕರಣದ ಹೆಸರು",
    "Power Level": "ವಿದ್ಯುತ್ ಬಳಕೆ ಮಟ್ಟ",
    "Low (LED/Charger - 15W)": "ಕಡಿಮೆ (LED/ಚಾರ್ಜರ್ - 15W)",
    "Medium (Fan/TV - 75W)": "ಮಧ್ಯಮ (ಫ್ಯಾನ್/ಟಿವಿ - 75W)",
    "High (Fridge/Mixer - 250W)": "ಹೆಚ್ಚು (ಫ್ರಿಡ್ಜ್/ಮಿಕ್ಸರ್ - 250W)",
    "Very High (AC/Geyser/Heater - 1500W)": "ಅತಿ ಹೆಚ್ಚು (ಎಸಿ/ಗೀಸರ್/ಹೀಟರ್ - 1500W)",
    "Add to Home": "ಮನೆಗೆ ಸೇರಿಸಿ",
    "Monthly Savings Goal Tracker": "ಮಾಸಿಕ ಉಳಿತಾಯ ಗುರಿ ಟ್ರ್ಯಾಕರ್",
    "Pick simple habit changes to see monthly & yearly savings:": "ಮಾಸಿಕ ಮತ್ತು ವಾರ್ಷಿಕ ಉಳಿತಾಯ ನೋಡಲು ಸರಳ ಬದಲಾವಣೆಗಳನ್ನು ಆರಿಸಿ:",
    "Run Geyser 10 mins less daily": "ಗೀಸರ್ ಅನ್ನು ದಿನಕ್ಕೆ 10 ನಿಮಿಷ ಕಡಿಮೆ ಬಳಸಿ",
    "Set AC to 24°C instead of 18°C": "ಎಸಿಯನ್ನು 18°C ಬದಲಿಗೆ 24°C ನಲ್ಲಿ ಇಡಿ",
    "Switch off TV/Set-top box at main plug": "ಟಿವಿ/ಸೆಟ್-ಟಾಪ್ ಬಾಕ್ಸ್ ಅನ್ನು ಮುಖ್ಯ ಸ್ವಿಚ್‌ನಿಂದ ಆಫ್ ಮಾಡಿ",
    "Use Washing Machine on full load only": "ವಾಷಿಂಗ್ ಮೆಷಿನ್ ಅನ್ನು ಪೂರ್ಣ ಲೋಡ್‌ನಲ್ಲಿ ಮಾತ್ರ ಬಳಸಿ",
    "Estimated Monthly Savings": "ಅಂದಾಜು ಮಾಸಿಕ ಉಳಿತಾಯ",
    "Estimated Yearly Savings": "ಅಂದಾಜು ವಾರ್ಷಿಕ ಉಳಿತಾಯ",
    "Share Summary on WhatsApp": "ವಾಟ್ಸಾಪ್‌ನಲ್ಲಿ ಸಾರಾಂಶ ಹಂಚಿಕೊಳ್ಳಿ",
    "LED Bulb": "ಎಲ್ಇಡಿ ಬಲ್ಬ್",
    "Ceiling Fan": "ಸೀಲಿಂಗ್ ಫ್ಯಾನ್",
    "Smart TV": "ಸ್ಮಾರ್ಟ್ ಟಿವಿ",
    "Refrigerator": "ಫ್ರಿಡ್ಜ್ (ರೆಫ್ರಿಜರೇಟರ್)",
    "Water Geyser": "ವಾಟರ್ ಗೀಸರ್",
    "Air Conditioner": "ಏರ್ ಕಂಡಿಷನರ್ (AC)",
    "Washing Machine": "ವಾಷಿಂಗ್ ಮೆಷಿನ್",
    "Mixer Grinder": "ಮಿಕ್ಸರ್ ಗ್ರೈಂಡರ್",
    "Wi-Fi Router": "ವೈ-ಫೈ ರೂಟರ್",
    "Switch off when leaving the room.": "ಕೋಣೆಯಿಂದ ಹೊರಹೋಗುವಾಗ ಸ್ವಿಚ್ ಆಫ್ ಮಾಡಿ.",
    "Clean blades monthly for better airflow.": "ಉತ್ತಮ ಗಾಳಿಗಾಗಿ ತಿಂಗಳಿಗೊಮ್ಮೆ ಫ್ಯಾನ್ ರೆಕ್ಕೆಗಳನ್ನು ಸ್ವಚ್ಛಗೊಳಿಸಿ.",
    "Turn off at the wall plug to stop standby power.": "ಸ್ಟ್ಯಾಂಡ್‌ಬೈ ವಿದ್ಯುತ್ ಉಳಿಸಲು ಮುಖ್ಯ ಪ್ಲಗ್ ಆಫ್ ಮಾಡಿ.",
    "Keep 2 inches gap from the wall for cooling.": "ಗಾಳಿಯಾಡಲು ಗೋಡೆಯಿಂದ 2 ಇಂಚು ಅಂತರವಿಡಿ.",
    "Use a 10-minute timer before bathing.": "ಸ್ನಾನಕ್ಕೆ ಮೊದಲು 10 ನಿಮಿಷಗಳ ಟೈಮರ್ ಬಳಸಿ.",
    "Set temperature to 24°C to save up to 20% power.": "20% ವಿದ್ಯುತ್ ಉಳಿಸಲು ತಾಪಮಾನವನ್ನು 24°C ಗೆ ಹೊಂದಿಸಿ.",
    "Wash with cold water to skip internal heating.": "ವಿದ್ಯುತ್ ಉಳಿಸಲು ತಣ್ಣೀರಿನಲ್ಲಿ ಬಟ್ಟೆ ಒಗೆಯಿರಿ.",
    "Grind in short bursts instead of continuous runs.": "ನಿರಂತರವಾಗಿ ಓಡಿಸುವ ಬದಲು ಸ್ವಲ್ಪ ಸ್ವಲ್ಪವೇ ರುಬ್ಬಿ.",
    "Turn off overnight if nobody is using internet.": "ರಾತ್ರಿ ವೇಳೆ ಇಂಟರ್ನೆಟ್ ಬಳಸದಿದ್ದರೆ ಆಫ್ ಮಾಡಿ."
}

@st.cache_data(show_spinner=False)
def auto_translate_kn(text):
    try:
        return GoogleTranslator(source="en", target="kn").translate(text)
    except Exception:
        return text

def tr(text, lang_code):
    if lang_code == "en" or not text:
        return text
    if text in KN_DICT:
        return KN_DICT[text]
    return auto_translate_kn(text)

def get_presets():
    return {
        "1 BHK (Basic)": [
            {"name": "LED Bulb", "emoji": "💡", "room": "Living Room", "watts": 12, "qty": 4, "hours": 6.0, "tip": "Switch off when leaving the room."},
            {"name": "Ceiling Fan", "emoji": "🌀", "room": "Bedroom", "watts": 75, "qty": 2, "hours": 10.0, "tip": "Clean blades monthly for better airflow."},
            {"name": "Smart TV", "emoji": "📺", "room": "Living Room", "watts": 100, "qty": 1, "hours": 4.0, "tip": "Turn off at the wall plug to stop standby power."},
            {"name": "Refrigerator", "emoji": "❄️", "room": "Kitchen", "watts": 150, "qty": 1, "hours": 12.0, "tip": "Keep 2 inches gap from the wall for cooling."},
            {"name": "Wi-Fi Router", "emoji": "📶", "room": "Living Room", "watts": 10, "qty": 1, "hours": 24.0, "tip": "Turn off overnight if nobody is using internet."},
        ],
        "2 BHK (Family)": [
            {"name": "LED Bulb", "emoji": "💡", "room": "Living Room", "watts": 12, "qty": 6, "hours": 6.0, "tip": "Switch off when leaving the room."},
            {"name": "Ceiling Fan", "emoji": "🌀", "room": "Bedroom", "watts": 75, "qty": 3, "hours": 12.0, "tip": "Clean blades monthly for better airflow."},
            {"name": "Smart TV", "emoji": "📺", "room": "Living Room", "watts": 110, "qty": 1, "hours": 5.0, "tip": "Turn off at the wall plug to stop standby power."},
            {"name": "Refrigerator", "emoji": "❄️", "room": "Kitchen", "watts": 180, "qty": 1, "hours": 14.0, "tip": "Keep 2 inches gap from the wall for cooling."},
            {"name": "Water Geyser", "emoji": "🚿", "room": "Bathroom", "watts": 2000, "qty": 1, "hours": 0.75, "tip": "Use a 10-minute timer before bathing."},
            {"name": "Washing Machine", "emoji": "👕", "room": "Bathroom", "watts": 500, "qty": 1, "hours": 1.0, "tip": "Wash with cold water to skip internal heating."},
            {"name": "Mixer Grinder", "emoji": "🥣", "room": "Kitchen", "watts": 500, "qty": 1, "hours": 0.3, "tip": "Grind in short bursts instead of continuous runs."},
        ],
        "3 BHK + AC": [
            {"name": "LED Bulb", "emoji": "💡", "room": "Living Room", "watts": 12, "qty": 8, "hours": 7.0, "tip": "Switch off when leaving the room."},
            {"name": "Ceiling Fan", "emoji": "🌀", "room": "Bedroom", "watts": 75, "qty": 4, "hours": 12.0, "tip": "Clean blades monthly for better airflow."},
            {"name": "Air Conditioner", "emoji": "❄️", "room": "Bedroom", "watts": 1500, "qty": 1, "hours": 6.0, "tip": "Set temperature to 24°C to save up to 20% power."},
            {"name": "Refrigerator", "emoji": "🧊", "room": "Kitchen", "watts": 200, "qty": 1, "hours": 15.0, "tip": "Keep 2 inches gap from the wall for cooling."},
            {"name": "Water Geyser", "emoji": "🚿", "room": "Bathroom", "watts": 2000, "qty": 2, "hours": 1.0, "tip": "Use a 10-minute timer before bathing."},
            {"name": "Smart TV", "emoji": "📺", "room": "Living Room", "watts": 120, "qty": 1, "hours": 5.0, "tip": "Turn off at the wall plug to stop standby power."},
            {"name": "Washing Machine", "emoji": "👕", "room": "Bathroom", "watts": 500, "qty": 1, "hours": 1.0, "tip": "Wash with cold water to skip internal heating."},
        ],
    }

def calculate_bill(items, season="Normal"):
    season_mult = 1.0
    if season == "Summer (+AC/Fan)":
        season_mult = 1.18
    elif season == "Winter/Monsoon (+Geyser)":
        season_mult = 1.12

    total_units = 0.0
    room_units = {"Living Room": 0.0, "Bedroom": 0.0, "Kitchen": 0.0, "Bathroom": 0.0}
    enriched = []

    for it in items:
        units = (it["watts"] * it["qty"] * it["hours"] * 30 / 1000.0) * season_mult
        total_units += units
        r = it.get("room", "Living Room")
        room_units[r] = room_units.get(r, 0.0) + units
        item_copy = dict(it)
        item_copy["units"] = round(units, 1)
        enriched.append(item_copy)

    # Karnataka / BESCOM style slab calculation (0-200 Gruha Jyothi eligible)
    if total_units <= 200:
        bill_amount = 0.0
    else:
        bill_amount = (100 * 4.75) + ((total_units - 100) * 7.00) + 110.0  # Energy + Fixed charge

    rate_per_unit = (bill_amount / total_units) if total_units > 0 else 6.5
    for it in enriched:
        it["cost"] = round(it["units"] * (rate_per_unit if total_units > 200 else 6.5))

    room_costs = {k: round(v * (rate_per_unit if total_units > 200 else 6.5)) for k, v in room_units.items()}
    enriched.sort(key=lambda x: x["units"], reverse=True)

    return round(total_units, 1), round(bill_amount), enriched, room_costs

def build_whatsapp_text(total_units, total_cost, items, lang_code):
    top = items[:3]
    header = tr("SparkSave: Home Electricity Doctor", lang_code)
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
        lines.append(f"{i}. {it['emoji']} {iname} - ₹{it['cost']}")
    if top:
        tip = tr(top[0]["tip"], lang_code)
        tip_lbl = tr("Best Tip", lang_code)
        lines.append(f"\n💡 *{tip_lbl}:* {tip}")
    return "\n".join(lines)
    
