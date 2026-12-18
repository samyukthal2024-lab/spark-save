import streamlit as st
from deep_translator import GoogleTranslator

# Fast dictionary for instant, accurate Kannada UI & appliance labels
KN_DICT = {
    "SparkSave: Smart Home Electricity Doctor": "ಸ್ಪಾರ್ಕ್‌ಸೇವ್: ಸ್ಮಾರ್ಟ್ ಹೋಮ್ ವಿದ್ಯುತ್ ವೈದ್ಯ",
    "Estimate your monthly power bill and save money without technical jargon.": "ತಾಂತ್ರಿಕ ಪದಗಳಿಲ್ಲದೆ ನಿಮ್ಮ ಮಾಸಿಕ ವಿದ್ಯುತ್ ಬಿಲ್ ಅಂದಾಜಿಸಿ ಮತ್ತು ಹಣ ಉಳಿಸಿ.",
    "Language": "ಭಾಷೆ",
    "Choose Home Preset": "ಮನೆಯ ಮಾದರಿ ಆಯ್ಕೆಮಾಡಿ",
    "1 BHK (Basic)": "1 BHK (ಸಾಮಾನ್ಯ)",
    "2 BHK (Family)": "2 BHK (ಕುಟುಂಬ)",
    "3 BHK + AC (Heavy)": "3 BHK + AC (ಹೆಚ್ಚು ಬಳಕೆ)",
    "Monthly Units (kWh)": "ಮಾಸಿಕ ಯೂನಿಟ್‌ಗಳು (kWh)",
    "Estimated Monthly Bill": "ಅಂದಾಜು ಮಾಸಿಕ ಬಿಲ್",
    "Gruha Jyothi Status": "ಗೃಹ ಜ್ಯೋತಿ ಸ್ಥಿತಿ",
    "Eligible (₹0 Bill!)": "ಅರ್ಹರಾಗಿದ್ದೀರಿ (₹0 ಬಿಲ್!)",
    "Above 200 Units Limit": "200 ಯೂನಿಟ್ ಮಿತಿಗಿಂತ ಹೆಚ್ಚು",
    "Appliances & Daily Usage": "ಉಪಕರಣಗಳು ಮತ್ತು ದೈನಂದಿನ ಬಳಕೆ",
    "Add Custom Appliance": "ಹೊಸ ಉಪಕರಣ ಸೇರಿಸಿ",
    "Appliance Name": "ಉಪಕರಣದ ಹೆಸರು",
    "Room": "ಕೊಠಡಿ",
    "Watts": "ವ್ಯಾಟ್ಸ್ (Watts)",
    "Quantity": "ಸಂಖ್ಯೆ",
    "Hours per Day": "ದಿನಕ್ಕೆ ಗಂಟೆಗಳು",
    "Add Appliance": "ಉಪಕರಣ ಸೇರಿಸಿ",
    "Room-by-Room Breakdown": "ಕೊಠಡಿವಾರು ಬಿಲ್ ವಿವರ",
    "Seasonal Bill Forecaster": "ಋತುಮಾನದ ಬಿಲ್ ಮುನ್ಸೂಚನೆ",
    "Summer (High Cooling)": "ಬೇಸಿಗೆ (ಹೆಚ್ಚು ಕೂಲಿಂಗ್)",
    "Monsoon (Normal)": "ಮಳೆಗಾಲ (ಸಾಮಾನ್ಯ)",
    "Winter (Low Cooling)": "ಚಳಿಗಾಲ (ಕಡಿಮೆ ಕೂಲಿಂಗ್)",
    "Habit Savings Tracker": "ಉಳಿತಾಯ ಅಭ್ಯಾಸ ಟ್ರ್ಯಾಕರ್",
    "Monthly Savings": "ಮಾಸಿಕ ಉಳಿತಾಯ",
    "Yearly Savings": "ವಾರ್ಷಿಕ ಉಳಿತಾಯ",
    "Share on WhatsApp": "WhatsApp ನಲ್ಲಿ ಹಂಚಿಕೊಳ್ಳಿ",
    "Living Room": "ಹಾಲ್ (Living Room)",
    "Bedroom": "ಮಲಗುವ ಕೋಣೆ",
    "Kitchen": "ಅಡುಗೆ ಮನೆ",
    "Bathroom": "ಸ್ನಾನಗೃಹ",
    "Other": "ಇತರೆ",
    "Ceiling Fan": "ಸೀಲಿಂಗ್ ಫ್ಯಾನ್",
    "LED Bulb": "LED ಬಲ್ಬ್",
    "LED TV": "LED ಟಿವಿ",
    "Wi-Fi Router": "ವೈ-ಫೈ ರೂಟರ್",
    "Refrigerator (Fridge)": "ಫ್ರಿಡ್ಜ್",
    "Mixer Grinder": "ಮಿಕ್ಸರ್ ಗ್ರೈಂಡರ್",
    "Water Purifier (RO)": "ವಾಟರ್ ಪ್ಯೂರಿಫೈಯರ್",
    "Induction Stove": "ಇಂಡಕ್ಷನ್ ಸ್ಟವ್",
    "Washing Machine": "ವಾಷಿಂಗ್ ಮೆಷಿನ್",
    "Water Heater (Geyser)": "ಗೀಸರ್ (ವಾಟರ್ ಹೀಟರ್)",
    "Split AC (1.5 Ton)": "ಸ್ಪ್ಲಿಟ್ AC (1.5 ಟನ್)",
    "Iron Box": "ಇಸ್ತ್ರಿ ಪೆಟ್ಟಿಗೆ",
    "Mobile Charger": "ಮೊಬೈಲ್ ಚಾರ್ಜರ್",
    "Laptop / PC": "ಲ್ಯಾಪ್‌ಟಾಪ್ / ಕಂಪ್ಯೂಟರ್",
}

@st.cache_data(show_spinner=False)
def _auto_translate_kn(text: str) -> str:
    try:
        return GoogleTranslator(source="en", target="kn").translate(text)
    except Exception:
        return text

def tr(text: str, lang: str = "English") -> str:
    """Translates English UI text or custom appliance names to Kannada."""
    if not text or lang == "English":
        return text
    if text in KN_DICT:
        return KN_DICT[text]
    return _auto_translate_kn(text)

def get_presets() -> dict:
    """Returns everyday Indian home appliance presets (name, room, watts, qty, hours)."""
    return {
        "1 BHK (Basic)": [
            {"name": "Ceiling Fan", "room": "Living Room", "watts": 75, "qty": 2, "hours": 10.0},
            {"name": "LED Bulb", "room": "Living Room", "watts": 9, "qty": 4, "hours": 6.0},
            {"name": "LED TV", "room": "Living Room", "watts": 80, "qty": 1, "hours": 4.0},
            {"name": "Refrigerator (Fridge)", "room": "Kitchen", "watts": 150, "qty": 1, "hours": 10.0},
            {"name": "Mobile Charger", "room": "Bedroom", "watts": 15, "qty": 2, "hours": 3.0},
        ],
        "2 BHK (Family)": [
            {"name": "Ceiling Fan", "room": "Living Room", "watts": 75, "qty": 3, "hours": 12.0},
            {"name": "LED Bulb", "room": "Living Room", "watts": 9, "qty": 6, "hours": 6.0},
            {"name": "LED TV", "room": "Living Room", "watts": 100, "qty": 1, "hours": 5.0},
            {"name": "Wi-Fi Router", "room": "Living Room", "watts": 12, "qty": 1, "hours": 24.0},
            {"name": "Refrigerator (Fridge)", "room": "Kitchen", "watts": 180, "qty": 1, "hours": 12.0},
            {"name": "Mixer Grinder", "room": "Kitchen", "watts": 500, "qty": 1, "hours": 0.3},
            {"name": "Washing Machine", "room": "Bathroom", "watts": 500, "qty": 1, "hours": 0.7},
            {"name": "Water Heater (Geyser)", "room": "Bathroom", "watts": 2000, "qty": 1, "hours": 0.5},
        ],
        "3 BHK + AC (Heavy)": [
            {"name": "Ceiling Fan", "room": "Living Room", "watts": 75, "qty": 4, "hours": 12.0},
            {"name": "LED Bulb", "room": "Living Room", "watts": 9, "qty": 8, "hours": 7.0},
            {"name": "Split AC (1.5 Ton)", "room": "Bedroom", "watts": 1500, "qty": 1, "hours": 6.0},
            {"name": "LED TV", "room": "Living Room", "watts": 120, "qty": 1, "hours": 5.0},
            {"name": "Wi-Fi Router", "room": "Living Room", "watts": 12, "qty": 1, "hours": 24.0},
            {"name": "Refrigerator (Fridge)", "room": "Kitchen", "watts": 200, "qty": 1, "hours": 12.0},
            {"name": "Washing Machine", "room": "Bathroom", "watts": 500, "qty": 1, "hours": 1.0},
            {"name": "Water Heater (Geyser)", "room": "Bathroom", "watts": 2000, "qty": 2, "hours": 0.5},
            {"name": "Laptop / PC", "room": "Bedroom", "watts": 65, "qty": 2, "hours": 6.0},
        ],
    }

def calculate_appliance_units(watts: float, qty: int, hours: float, days: int = 30) -> float:
    """Calculates monthly kWh units for a single appliance entry."""
    return round((watts * qty * hours * days) / 1000.0, 2)

def calculate_bescom_bill(units: float, gruha_jyothi: bool = True) -> dict:
    """Calculates Karnataka ESCOM slab bill with optional Gruha Jyothi 200-unit waiver."""
    units = max(0.0, float(units))
    if gruha_jyothi and units <= 200:
        return {
            "units": round(units, 1),
            "energy_charge": 0.0,
            "fixed_charge": 0.0,
            "tax": 0.0,
            "total_bill": 0.0,
            "is_free": True,
        }

    # Standard Karnataka domestic slab structure (above 200 units or non-subsidy)
    fixed_charge = 110.0 * 2  # Assumed 2 kW sanctioned load base
    if units <= 100:
        energy_charge = units * 4.75
    elif units <= 200:
        energy_charge = (100 * 4.75) + ((units - 100) * 7.00)
    else:
        energy_charge = (100 * 4.75) + (100 * 7.00) + ((units - 200) * 8.50)

    tax = energy_charge * 0.09
    total_bill = round(energy_charge + fixed_charge + tax, 2)
    return {
        "units": round(units, 1),
        "energy_charge": round(energy_charge, 2),
        "fixed_charge": round(fixed_charge, 2),
        "tax": round(tax, 2),
        "total_bill": total_bill,
        "is_free": False,
    }

def get_habit_tips() -> list:
    """Returns everyday electricity-saving habits and approximate monthly unit savings."""
    return [
        {"id": "ac_24", "label": "Set AC temperature to 24°C instead of 18°C", "units_saved": 45.0},
        {"id": "geyser_timer", "label": "Switch off Geyser immediately after 15 mins", "units_saved": 30.0},
        {"id": "standby_off", "label": "Turn off TV & Wi-Fi plug switches at night", "units_saved": 12.0},
        {"id": "fan_speed", "label": "Use ceiling fans at medium speed (3 instead of 5)", "units_saved": 10.0},
        {"id": "fridge_gap", "label": "Keep fridge 6 inches away from wall & avoid hot food", "units_saved": 15.0},
    ]

def get_seasonal_forecast(base_units: float) -> dict:
    """Projects monthly units across Summer, Monsoon, and Winter."""
    return {
        "Summer (High Cooling)": round(base_units * 1.25, 1),
        "Monsoon (Normal)": round(base_units * 1.00, 1),
        "Winter (Low Cooling)": round(base_units * 0.85, 1),
    }
    
