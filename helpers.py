# helpers.py - SparkSave Zero-Jargon Engine
from io import BytesIO
from gtts import gTTS

ROOMS = {
    "🛏️ Bedroom": [
        {"name": "Ceiling Fan", "emoji": "🌀", "watts": 75, "hrs": 10, "tip": "Use regulator speed 3–4 instead of full speed at night to save 20%."},
        {"name": "Air Conditioner (AC)", "emoji": "❄️", "watts": 1500, "hrs": 4, "tip": "Set AC to 24°C instead of 18°C—every degree saves ~6% on your bill."},
        {"name": "Air Cooler", "emoji": "🌬️", "watts": 200, "hrs": 6, "tip": "Keep a window slightly open for fresh air so the motor works less."},
        {"name": "LED Tube / Bulb", "emoji": "💡", "watts": 18, "hrs": 6, "tip": "Switch off lights when leaving a room for more than 5 minutes."},
    ],
    "🍳 Kitchen": [
        {"name": "Fridge (24 Hours)", "emoji": "🧊", "watts": 150, "hrs": 10, "tip": "Keep fridge 6 inches away from the wall and avoid putting hot food inside."},
        {"name": "Mixer / Grinder", "emoji": "🌪️", "watts": 500, "hrs": 0.5, "tip": "Soak grains/dal before grinding to cut mixer run time in half."},
        {"name": "Microwave Oven", "emoji": "🍲", "watts": 1200, "hrs": 0.5, "tip": "Turn off the wall switch after heating—standby displays waste power."},
        {"name": "Induction / Kettle", "emoji": "☕", "watts": 1800, "hrs": 1, "tip": "Boil only the exact cups of water you need."},
    ],
    "🛋️ Living Room": [
        {"name": "TV + Set-Top Box", "emoji": "📺", "watts": 110, "hrs": 5, "tip": "Turn off the main wall plug at night—red standby light eats power 24/7."},
        {"name": "Wi-Fi Router", "emoji": "📶", "watts": 12, "hrs": 24, "tip": "Very low cost, but switching off overnight saves ~₹150 a year."},
        {"name": "Laptop / Phone Chargers", "emoji": "🔌", "watts": 45, "hrs": 4, "tip": "Unplug chargers once full—plugged-in chargers still draw tiny power."},
    ],
    "🚿 Bathroom & Utility": [
        {"name": "Water Heater (Geyser)", "emoji": "🚿", "watts": 2000, "hrs": 1, "tip": "Turn off the geyser switch immediately after heating—biggest bill saver!"},
        {"name": "Washing Machine", "emoji": "🧺", "watts": 500, "hrs": 1, "tip": "Run full loads with cold water instead of hot wash to save huge power."},
        {"name": "Iron Box", "emoji": "👔", "watts": 1000, "hrs": 0.5, "tip": "Iron all clothes for the week in one go instead of heating daily."},
    ]
}

AGE_OPTIONS = {
    "🟢 Brand New (0–2 yrs)": 0.85,
    "🟡 Normal Age (3–6 yrs)": 1.0,
    "🔴 Old Appliance (7+ yrs)": 1.35
}

USE_OPTIONS = {
    "🌙 Light Use": 0.6,
    "☀️ Normal Daily Use": 1.0,
    "🔥 Heavy Use": 1.5
}

def calc_item(watts, base_hrs, qty, age, use):
    units = (watts * base_hrs * USE_OPTIONS[use] * AGE_OPTIONS[age] * qty * 30) / 1000.0
    cost = units * 6.5
    return round(units, 1), round(cost)

def get_badge(cost):
    if cost >= 500:
        return "🔴 High Bill Maker"
    elif cost >= 150:
        return "🟡 Medium User"
    return "🟢 Pocket Friendly"

def check_bill_shock(last_bill, this_bill, new_appliance):
    if last_bill <= 0:
        return "ℹ️ Enter last month's bill to check."
    diff = this_bill - last_bill
    pct = (diff / last_bill) * 100
    if pct <= 12:
        return f"🟢 **Normal Bill:** Your bill changed by ₹{diff} ({pct:.0f}%), which is normal."
    elif new_appliance:
        return f"🟡 **Expected Jump (+₹{diff}):** Your bill rose {pct:.0f}%, likely due to your new appliance or guests."
    else:
        return f"🔴 **High Jump Alert (+₹{diff} / +{pct:.0f}%):** Possible meter issue or hidden load! Turn off ALL switches at home for 10 mins—if the meter light still blinks fast, call your electricity board."

def make_whatsapp_text(total_cost, total_units, items):
    top = sorted(items, key=lambda x: x["cost"], reverse=True)[:3]
    lines = [
        "⚡ *SparkSave — Home Electricity Check*",
        f"💰 Estimated Monthly Bill: *₹{total_cost}*",
        f"📊 Total Usage: *{total_units} units*",
        "",
        "🔥 *Top 3 Bill Makers at Home:*"
    ]
    for i, it in enumerate(top, 1):
        lines.append(f"{i}. {it['emoji']} {it['name']} (x{it['qty']}) — ₹{it['cost']}/mo")
    if top:
        lines.append(f"\n💡 *Best Tip:* {top[0]['tip']}")
    return "\n".join(lines)

def generate_audio(text):
    tts = gTTS(text=text, lang="en")
    fp = BytesIO()
    tts.write_to_fp(fp)
    fp.seek(0)
    return fp
      
