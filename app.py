import urllib.parse
import pandas as pd
import plotly.express as px
import streamlit as st
from helpers import (
    calculate_appliance_units,
    calculate_bescom_bill,
    get_habit_tips,
    get_presets,
    get_seasonal_forecast,
    tr,
)

st.set_page_config(page_title="SparkSave", page_icon="⚡", layout="centered")

lang = st.sidebar.radio("🌐 Language / ಭಾಷೆ", ["English", "ಕನ್ನಡ (Kannada)"])
active_lang = "Kannada" if "Kannada" in lang else "English"

st.title(f"⚡ {tr('SparkSave: Smart Home Electricity Doctor', active_lang)}")
st.caption(tr("Estimate your monthly power bill and save money without technical jargon.", active_lang))

presets = get_presets()
preset_keys = list(presets.keys())
selected_preset = st.selectbox(
    tr("Choose Home Preset", active_lang),
    preset_keys,
    format_func=lambda x: tr(x, active_lang),
)

gruha_jyothi = st.toggle(
    "Gruha Jyothi (200 Units Free Scheme)" if active_lang == "English" else "ಗೃಹ ಜ್ಯೋತಿ (200 ಯೂನಿಟ್ ಉಚಿತ ಯೋಜನೆ)",
    value=True,
)

if "last_preset" not in st.session_state or st.session_state.last_preset != selected_preset:
    st.session_state.appliances = [dict(item) for item in presets[selected_preset]]
    st.session_state.last_preset = selected_preset

with st.expander(f"➕ {tr('Add Custom Appliance', active_lang)}"):
    with st.form("add_appliance_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        new_name = c1.text_input(tr("Appliance Name", active_lang), placeholder="e.g., Air Cooler")
        new_room = c2.selectbox(
            tr("Room", active_lang),
            ["Living Room", "Bedroom", "Kitchen", "Bathroom", "Other"],
            format_func=lambda r: tr(r, active_lang),
        )
        c3, c4, c5 = st.columns(3)
        new_watts = c3.number_input(tr("Watts", active_lang), min_value=1, max_value=10000, value=100)
        new_qty = c4.number_input(tr("Quantity", active_lang), min_value=1, max_value=50, value=1)
        new_hours = c5.number_input(tr("Hours per Day", active_lang), min_value=0.1, max_value=24.0, value=2.0, step=0.5)
        if st.form_submit_button(tr("Add Appliance", active_lang)) and new_name.strip():
            st.session_state.appliances.append({
                "name": new_name.strip(),
                "room": new_room,
                "watts": new_watts,
                "qty": new_qty,
                "hours": new_hours,
            })

rows = []
for item in st.session_state.appliances:
    units = calculate_appliance_units(item["watts"], item["qty"], item["hours"])
    rows.append({
        "Appliance": tr(item["name"], active_lang),
        "Room": tr(item["room"], active_lang),
        "Qty": item["qty"],
        "Hours/Day": item["hours"],
        "Units (kWh)": units,
    })

df = pd.DataFrame(rows)
total_units = df["Units (kWh)"].sum() if not df.empty else 0.0
bill_info = calculate_bescom_bill(total_units, gruha_jyothi=gruha_jyothi)

m1, m2, m3 = st.columns(3)
m1.metric(tr("Monthly Units (kWh)", active_lang), f"{bill_info['units']} kWh")
m2.metric(tr("Estimated Monthly Bill", active_lang), f"₹{bill_info['total_bill']:,.0f}")
status_text = tr("Eligible (₹0 Bill!)", active_lang) if bill_info["is_free"] else tr("Above 200 Units Limit", active_lang)
m3.metric(tr("Gruha Jyothi Status", active_lang), status_text)

tab1, tab2, tab3 = st.tabs([
    f"🏠 {tr('Appliances & Daily Usage', active_lang)}",
    f"📊 {tr('Room-by-Room Breakdown', active_lang)}",
    f"💰 {tr('Habit Savings Tracker', active_lang)}",
])

with tab1:
    st.dataframe(df, use_container_width=True, hide_index=True)

with tab2:
    if not df.empty:
        room_df = df.groupby("Room", as_index=False)["Units (kWh)"].sum()
        fig = px.pie(room_df, names="Room", values="Units (kWh)", hole=0.4)
        st.plotly_chart(fig, use_container_width=True)

    st.subheader(f"🌦️ {tr('Seasonal Bill Forecaster', active_lang)}")
    forecast = get_seasonal_forecast(total_units)
    f_cols = st.columns(3)
    for i, (season, s_units) in enumerate(forecast.items()):
        s_bill = calculate_bescom_bill(s_units, gruha_jyothi=gruha_jyothi)["total_bill"]
        f_cols[i].metric(tr(season, active_lang), f"₹{s_bill:,.0f}", f"{s_units} kWh")

with tab3:
    tips = get_habit_tips()
    saved_units = 0.0
    for tip in tips:
        if st.checkbox(f"{tr(tip['label'], active_lang)} (-{tip['units_saved']:.0f} kWh)"):
            saved_units += tip["units_saved"]

    new_units = max(0.0, total_units - saved_units)
    new_bill = calculate_bescom_bill(new_units, gruha_jyothi=gruha_jyothi)["total_bill"]
    monthly_saved_rs = max(0.0, bill_info["total_bill"] - new_bill)

    s1, s2 = st.columns(2)
    s1.metric(tr("Monthly Savings", active_lang), f"₹{monthly_saved_rs:,.0f}", f"-{saved_units:.0f} kWh")
    s2.metric(tr("Yearly Savings", active_lang), f"₹{monthly_saved_rs * 12:,.0f}")

summary_msg = (
    f"⚡ SparkSave Estimate:\n"
    f"• Monthly Usage: {bill_info['units']} kWh\n"
    f"• Estimated Bill: ₹{bill_info['total_bill']:,.0f}\n"
    f"• Status: {status_text}"
)
wa_url = f"https://wa.me{urllib.parse.quote(summary_msg)}"
st.link_button(f"📲 {tr('Share on WhatsApp', active_lang)}", wa_url, use_container_width=True)
