# app.py - SparkSave: Universal Multi-Language Smart Electricity Helper
import streamlit as st
from helpers import (
    LANGUAGES, tr, ROOMS, ROOM_EMOJIS,
    AGE_MULTIPLIERS, USE_MULTIPLIERS, UPGRADE_DB,
    calc_item, get_badge, reverse_bill_estimate,
    check_bill_shock, make_whatsapp_text, generate_audio
)

st.set_page_config(page_title="SparkSave", page_icon="⚡", layout="centered")

col_head, col_lang = st.columns([3, 2])
with col_head:
    st.title("⚡ SparkSave")
with col_lang:
    selected_lang = st.selectbox("🌐 Language / ಭಾಷೆ / भाषा", list(LANGUAGES.keys()))

lc = LANGUAGES[selected_lang]
st.caption(tr("No watts, no kWh, no confusion—just tap what you have at home!", lc))

tab_labels = [
    "🏠 " + tr("My Home Bill", lc),
    "🔮 " + tr("Know Only Bill?", lc),
    "🔄 " + tr("Old vs New", lc),
    "🚨 " + tr("Bill Shock", lc),
    "👻 " + tr("Hidden Power", lc)
]
tab1, tab2, tab3, tab4, tab5 = st.tabs(tab_labels)

with tab1:
    st.subheader("1️⃣ " + tr("Tap Your Rooms & Appliances", lc))
    selected_items = []

    age_keys = list(AGE_MULTIPLIERS.keys())
    age_translated = {tr(k, lc): k for k in age_keys}

    use_keys = list(USE_MULTIPLIERS.keys())
    use_translated = {tr(k, lc): k for k in use_keys}

    for room_name, appliances in ROOMS.items():
        room_title = f"{ROOM_EMOJIS[room_name]} {tr(room_name, lc)}"
        with st.expander(room_title, expanded=(room_name == "Bedroom")):
            for app in appliances:
                key_prefix = f"{room_name}_{app['name']}"
                display_name = tr(app["name"], lc)
                col1, col2 = st.columns([3, 1])
                with col1:
                    checked = st.checkbox(f"{app['emoji']} **{display_name}**", key=f"{key_prefix}_chk")
                with col2:
                    qty = st.number_input(tr("How many?", lc), min_value=1, max_value=10, value=1, key=f"{key_prefix}_qty", label_visibility="collapsed")

                if checked:
                    c1, c2 = st.columns(2)
                    with c1:
                        age_choice = st.selectbox(tr("How old is it?", lc), list(age_translated.keys()), index=1, key=f"{key_prefix}_age")
                    with c2:
                        use_choice = st.selectbox(tr("How much do you use it?", lc), list(use_translated.keys()), index=1, key=f"{key_prefix}_use")

                    units, cost = calc_item(app["watts"], app["hrs"], qty, age_translated[age_choice], use_translated[use_choice])
                    badge = get_badge(cost, lc)
                    mo_lbl = tr("month", lc)
                    st.info(f"**₹{cost} / {mo_lbl}** • {badge}")
                    selected_items.append({
                        "name": app["name"], "emoji": app["emoji"],
                        "qty": qty, "units": units, "cost": cost, "tip": app["tip"]
                    })

    st.divider()
    st.subheader("2️⃣ " + tr("Your Monthly Summary", lc))

    if not selected_items:
        st.warning("👆 " + tr("Open any room above and tick the appliances you use!", lc))
    else:
        total_cost = sum(x["cost"] for x in selected_items)
        total_units = round(sum(x["units"] for x in selected_items), 1)

        m1, m2 = st.columns(2)
        m1.metric("💰 " + tr("Estimated Monthly Bill", lc), f"₹{total_cost}")
        m2.metric("⚡ " + tr("Total Home Units", lc), f"{total_units} units")

        # Everyday value comparison (Petrol & Mobile Recharge)
        petrol_liters = round(total_cost / 103.0, 1)
        recharge_months = round(total_cost / 299.0, 1)
        comp_msg = f"Equals {petrol_liters} liters of petrol or {recharge_months} months of mobile recharge!"
        st.caption("🛵 " + tr(comp_msg, lc))

        # Beat the Slab Warning
        st.write("**🎯 " + tr("200-Unit Free / Low-Slab Meter:", lc) + "**")
        st.progress(min(total_units / 200.0, 1.0))
        if total_units <= 180:
            rem = round(200 - total_units, 1)
            st.success("🟢 " + tr(f"Safe Zone! {rem} units below the 200-unit slab limit.", lc))
        elif total_units <= 200:
            rem = round(200 - total_units, 1)
            st.warning("🟡 " + tr(f"Careful! Only {rem} units away from crossing 200 units!", lc))
        else:
            over = round(total_units - 200, 1)
            st.error("🔴 " + tr(f"Slab Crossed! {over} units over 200—bill rate jumps sharply!", lc))

        # Top 3 Money Savers
        st.subheader("💡 " + tr("Top 3 Easy Ways to Save Money", lc))
        top_three = sorted(selected_items, key=lambda x: x["cost"], reverse=True)[:3]
        for idx, item in enumerate(top_three, 1):
            iname = tr(item["name"], lc)
            itip = tr(item["tip"], lc)
            st.write(f"**{idx}. {item['emoji']} {iname} (₹{item['cost']}/mo):** {itip}")

        # Audio Read-Aloud Button (Speaks in ANY selected language!)
        if st.button("🔊 " + tr("Listen to My Result", lc)):
            speech_en = (
                f"Your estimated monthly bill is {total_cost} rupees, using {total_units} units. "
                f"Your biggest bill maker is {top_three[0]['name']}. Tip: {top_three[0]['tip']}"
            )
            translated_speech = tr(speech_en, lc)
            st.audio(generate_audio(translated_speech, lc), format="audio/mp3")

        # WhatsApp Family Share Box
        with st.expander("📲 " + tr("Share Summary on WhatsApp", lc)):
            wa_text = make_whatsapp_text(total_cost, total_units, selected_items, lc)
            st.code(wa_text, language="text")

with tab2:
    st.subheader("🔮 " + tr("Tell Me Your Last Bill (No Appliance Selection Needed)", lc))
    st.write(tr("Don't want to select appliances? Just enter your last bill amount:", lc))
    bill_in = st.number_input(tr("Last Electricity Bill Amount (₹)", lc), min_value=100, max_value=50000, value=1400, step=100)
    est_u, prof, big, stip = reverse_bill_estimate(bill_in)
    st.metric(tr("Estimated Units Used", lc), f"~{est_u} units")
    st.info(
        f"**🏠 {tr('Likely Home Setup', lc)}:** {tr(prof, lc)}\n\n"
        f"**🔥 {tr('Biggest Bill Culprit', lc)}:** {tr(big, lc)}\n\n"
        f"**💡 {tr('Fast Action Tip', lc)}:** {tr(stip, lc)}"
    )

with tab3:
    st.subheader("🔄 " + tr("Should I Buy a New Appliance?", lc))
    st.write(tr("See how fast a new energy-saving appliance pays for itself:", lc))
    up_keys = list(UPGRADE_DB.keys())
    up_translated = {tr(k, lc): k for k in up_keys}
    choice_lbl = st.selectbox(tr("Pick an old appliance to replace:", lc), list(up_translated.keys()))
    data = UPGRADE_DB[up_translated[choice_lbl]]
    months_payback = round(data["new_cost"] / data["monthly_save"], 1)
    yearly_save = data["monthly_save"] * 12

    c1, c2, c3 = st.columns(3)
    c1.metric(tr("New Item Price", lc), f"₹{data['new_cost']}")
    c2.metric(tr("Yearly Bill Saved", lc), f"₹{yearly_save}/yr")
    c3.metric(tr("Free Money After", lc), f"{months_payback} mos")
    st.success("✅ " + tr(f"You save ₹{data['monthly_save']}/month! After {months_payback} months, the new appliance has completely paid for itself.", lc))

with tab4:
    st.subheader("🚨 " + tr("Why Did My Bill Jump?", lc))
    b1 = st.number_input(tr("Last Month's Bill (₹)", lc), min_value=0, value=1200, step=100)
    b2 = st.number_input(tr("This Month's Bill (₹)", lc), min_value=0, value=1800, step=100)
    new_app = st.checkbox(tr("We bought a new AC/Fridge/Geyser OR had guests staying", lc))
    if st.button(tr("Check My Bill", lc)):
        st.markdown(check_bill_shock(b1, b2, new_app, lc))

with tab5:
    st.subheader("👻 " + tr("Hidden 'Vampire' Power Check", lc))
    st.write(tr("Tick the things you leave plugged in or on red standby light at night:", lc))
    v1 = st.checkbox("📺 " + tr("TV & Set-Top Box left on red standby light", lc))
    v2 = st.checkbox("🔌 " + tr("Phone / Laptop chargers left plugged into the wall", lc))
    v3 = st.checkbox("🍲 " + tr("Microwave / Washing Machine wall switch left ON", lc))
    v4 = st.checkbox("📶 " + tr("Wi-Fi Router running all night while sleeping", lc))

    yearly_waste = (v1 * 550) + (v2 * 250) + (v3 * 400) + (v4 * 180)
    st.metric("💸 " + tr("Money Wasted While You Sleep", lc), f"₹{yearly_waste} / year")
    if yearly_waste > 0:
        st.info(tr("Flipping off wall switches before bed saves this money for free!", lc))
    
