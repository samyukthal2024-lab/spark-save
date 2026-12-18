import urllib.parse
import streamlit as st
from helpers import tr, get_presets, calculate_bill, build_whatsapp_text

st.set_page_config(page_title="SparkSave", page_icon="⚡", layout="centered")

# Top Language Toggle (Text-only English <-> Kannada)
lang_choice = st.radio(
    "🌐 Language / ಭಾಷೆ",
    options=["English", "ಕನ್ನಡ (Kannada)"],
    horizontal=True
)
lang = "kn" if "Kannada" in lang_choice else "en"

st.title(f"⚡ {tr('SparkSave: Home Electricity Doctor', lang)}")

# 1. Home Preset & Season Selector
presets = get_presets()
col1, col2 = st.columns(2)
with col1:
    preset_label = st.selectbox(
        tr("Choose Home Type (1-Tap Preset)", lang),
        options=list(presets.keys()),
        format_func=lambda x: tr(x, lang)
    )
with col2:
    season = st.selectbox(
        tr("Season Mode", lang),
        options=["Normal", "Summer (+AC/Fan)", "Winter/Monsoon (+Geyser)"],
        format_func=lambda x: tr(x, lang)
    )

# Initialize session state items when preset changes
if "active_preset" not in st.session_state or st.session_state.active_preset != preset_label:
    st.session_state.active_preset = preset_label
    st.session_state.items = [dict(x) for x in presets[preset_label]]

# 2. Adjust Appliances & Add Custom Appliance
with st.expander(f"🛠️ {tr('Add or Adjust Appliances', lang)}", expanded=False):
    for idx, item in enumerate(st.session_state.items):
        c1, c2, c3 = st.columns([2, 1, 1])
        with c1:
            st.markdown(f"**{item['emoji']} {tr(item['name'], lang)}**")
        with c2:
            item["qty"] = st.number_input(
                tr("Quantity", lang), min_value=0, max_value=20,
                value=int(item["qty"]), key=f"qty_{idx}"
            )
        with c3:
            item["hours"] = st.number_input(
                tr("Daily Hours", lang), min_value=0.0, max_value=24.0,
                value=float(item["hours"]), step=0.5, key=f"hrs_{idx}"
            )

    st.divider()
    st.subheader(f"➕ {tr('Add Custom Appliance', lang)}")
    new_name = st.text_input(tr("Appliance Name", lang), placeholder="e.g., Iron Box, Cooler")
    nc1, nc2 = st.columns(2)
    with nc1:
        power_tier = st.selectbox(
            tr("Power Level", lang),
            options=[
                "Low (LED/Charger - 15W)",
                "Medium (Fan/TV - 75W)",
                "High (Fridge/Mixer - 250W)",
                "Very High (AC/Geyser/Heater - 1500W)"
            ],
            format_func=lambda x: tr(x, lang)
        )
    with nc2:
        new_room = st.selectbox(
            tr("Room-by-Room Bill Breakdown", lang),
            options=["Living Room", "Bedroom", "Kitchen", "Bathroom"],
            format_func=lambda x: tr(x, lang)
        )

    if st.button(tr("Add to Home", lang)) and new_name.strip():
        watt_map = {
            "Low (LED/Charger - 15W)": 15,
            "Medium (Fan/TV - 75W)": 75,
            "High (Fridge/Mixer - 250W)": 250,
            "Very High (AC/Geyser/Heater - 1500W)": 1500
        }
        st.session_state.items.append({
            "name": new_name.strip(),
            "emoji": "🔌",
            "room": new_room,
            "watts": watt_map[power_tier],
            "qty": 1,
            "hours": 1.0,
            "tip": "Switch off when leaving the room."
        })
        st.rerun()

# Calculate Bill & Breakdown
total_units, total_cost, enriched_items, room_costs = calculate_bill(st.session_state.items, season)

# 3. Main Bill & Gruha Jyothi Banner
m1, m2 = st.columns(2)
m1.metric(tr("Estimated Monthly Bill", lang), f"₹{total_cost}")
m2.metric(tr("Total Usage", lang), f"{total_units} Units")

if total_units <= 200:
    rem = round(200 - total_units, 1)
    st.success(f"✅ **{tr('Gruha Jyothi Status', lang)}:** {tr('FREE BILL (Under 200 Units!)', lang)} ({rem} {tr('Units away from losing Free Electricity', lang)})")
else:
    st.warning(f"⚠️ **{tr('Gruha Jyothi Status', lang)}:** {tr('Above 200 Units - Standard Tariff Applies', lang)}")

# 4. Top 3 Bill Makers & Best Tip
st.subheader(f"🔥 {tr('Top 3 Bill Makers at Home', lang)}")
for it in enriched_items[:3]:
    if it["units"] > 0:
        st.info(
            f"{it['emoji']} **{tr(it['name'], lang)}** — ₹{it['cost']} ({it['units']} units)\n\n"
            f"💡 *{tr('Best Tip', lang)}:* {tr(it['tip'], lang)}"
        )

# 5. Room-by-Room Breakdown
st.subheader(f"🏠 {tr('Room-by-Room Bill Breakdown', lang)}")
r_cols = st.columns(2)
for i, (room_name, r_cost) in enumerate(room_costs.items()):
    r_cols[i % 2].metric(tr(room_name, lang), f"₹{r_cost}")

# 6. Monthly Savings Goal Tracker
st.subheader(f"🎯 {tr('Monthly Savings Goal Tracker', lang)}")
st.caption(tr("Pick simple habit changes to see monthly & yearly savings:", lang))

habits = {
    "Run Geyser 10 mins less daily": 140,
    "Set AC to 24°C instead of 18°C": 450,
    "Switch off TV/Set-top box at main plug": 85,
    "Use Washing Machine on full load only": 110
}
monthly_saved = 0
for h_text, save_val in habits.items():
    if st.checkbox(f"{tr(h_text, lang)} (+₹{save_val}/mo)"):
        monthly_saved += save_val

if monthly_saved > 0:
    s1, s2 = st.columns(2)
    s1.metric(tr("Estimated Monthly Savings", lang), f"₹{monthly_saved}")
    s2.metric(tr("Estimated Yearly Savings", lang), f"₹{monthly_saved * 12}")

# 7. WhatsApp Text Share
wa_msg = build_whatsapp_text(total_units, total_cost, enriched_items, lang)
wa_url = f"https://wa.me{urllib.parse.quote(wa_msg)}"
st.link_button(f"📲 {tr('Share Summary on WhatsApp', lang)}", wa_url, use_container_width=True)
