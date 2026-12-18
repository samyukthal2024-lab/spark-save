# app.py - SparkSave: Simple Electricity Helper for Everyone
import streamlit as st
from helpers import (
    ROOMS, AGE_OPTIONS, USE_OPTIONS,
    calc_item, get_badge, check_bill_shock,
    make_whatsapp_text, generate_audio
)

st.set_page_config(page_title="SparkSave", page_icon="⚡", layout="centered")

st.title("⚡ SparkSave")
st.caption("No watts, no kWh, no confusion—just tap what you have at home!")

tab1, tab2, tab3 = st.tabs(["🏠 My Home Bill", "🚨 Bill Shock Check", "👻 Hidden Power"])

with tab1:
    st.subheader("1️⃣ Tap Your Rooms & Appliances")
    selected_items = []

    for room_name, appliances in ROOMS.items():
        with st.expander(room_name, expanded=(room_name == "🛏️ Bedroom")):
            for app in appliances:
                key_prefix = f"{room_name}_{app['name']}"
                col1, col2 = st.columns([3, 1])
                with col1:
                    checked = st.checkbox(f"{app['emoji']} **{app['name']}**", key=f"{key_prefix}_chk")
                with col2:
                    qty = st.number_input("How many?", min_value=1, max_value=10, value=1, key=f"{key_prefix}_qty", label_visibility="collapsed")

                if checked:
                    c1, c2 = st.columns(2)
                    with c1:
                        age = st.selectbox("How old is it?", list(AGE_OPTIONS.keys()), index=1, key=f"{key_prefix}_age")
                    with c2:
                        use = st.selectbox("How much do you use it?", list(USE_OPTIONS.keys()), index=1, key=f"{key_prefix}_use")

                    units, cost = calc_item(app["watts"], app["hrs"], qty, age, use)
                    badge = get_badge(cost)
                    st.info(f"Est. Cost: **₹{cost}/month** • {badge}")
                    selected_items.append({
                        "name": app["name"], "emoji": app["emoji"],
                        "qty": qty, "units": units, "cost": cost, "tip": app["tip"]
                    })

    st.divider()
    st.subheader("2️⃣ Your Monthly Summary")

    if not selected_items:
        st.warning("👆 Open any room above and tick the appliances you use!")
    else:
        total_cost = sum(x["cost"] for x in selected_items)
        total_units = round(sum(x["units"] for x in selected_items), 1)

        m1, m2 = st.columns(2)
        m1.metric("💰 Estimated Monthly Bill", f"₹{total_cost}")
        m2.metric("⚡ Total Home Units", f"{total_units} units")

        # Beat the Slab Warning (200-unit free/low slab threshold)
        st.write("**🎯 200-Unit Free / Low-Slab Meter:**")
        progress = min(total_units / 200.0, 1.0)
        st.progress(progress)
        if total_units <= 180:
            st.success(f"🟢 **Safe Zone!** You are {round(200 - total_units, 1)} units below the 200-unit slab limit.")
        elif total_units <= 200:
            st.warning(f"🟡 **Careful!** Only {round(200 - total_units, 1)} units away from crossing 200 units!")
        else:
            st.error(f"🔴 **Slab Crossed!** You are {round(total_units - 200, 1)} units over 200—your bill rate jumps sharply!")

        # Top 3 Money Savers
        st.subheader("💡 Top 3 Easy Ways to Save Money")
        top_three = sorted(selected_items, key=lambda x: x["cost"], reverse=True)[:3]
        for idx, item in enumerate(top_three, 1):
            st.write(f"**{idx}. {item['emoji']} {item['name']} (₹{item['cost']}/mo):** {item['tip']}")

        # Audio Read-Aloud Button
        if st.button("🔊 Listen to My Result"):
            speech = (
                f"Your estimated monthly electricity bill is {total_cost} rupees, using {total_units} units. "
                f"Your biggest bill maker is {top_three[0]['name']}, costing {top_three[0]['cost']} rupees a month. "
                f"Tip: {top_three[0]['tip']}"
            )
            audio_fp = generate_audio(speech)
            st.audio(audio_fp, format="audio/mp3")

        # WhatsApp Family Share Box
        with st.expander("📲 Share Summary on WhatsApp"):
            wa_text = make_whatsapp_text(total_cost, total_units, selected_items)
            st.code(wa_text, language="text")
            st.caption("Tap the copy icon in the top-right corner of the box above and paste into your family WhatsApp group!")

with tab2:
    st.subheader("🚨 Why Did My Bill Jump?")
    st.write("Enter two numbers from your paper bills to check if your meter might have an issue:")
    b1 = st.number_input("Last Month's Bill (₹)", min_value=0, value=1200, step=100)
    b2 = st.number_input("This Month's Bill (₹)", min_value=0, value=1800, step=100)
    new_app = st.checkbox("We bought a new AC/Fridge/Geyser OR had guests staying")
    if st.button("Check My Bill"):
        st.markdown(check_bill_shock(b1, b2, new_app))

with tab3:
    st.subheader("👻 Hidden 'Vampire' Power Check")
    st.write("Tick the things you leave plugged in or on red standby light at night:")
    v1 = st.checkbox("📺 TV & Set-Top Box left on red standby light")
    v2 = st.checkbox("🔌 Phone / Laptop chargers left plugged into the wall")
    v3 = st.checkbox("🍲 Microwave / Washing Machine wall switch left ON")
    v4 = st.checkbox("📶 Wi-Fi Router running all night while sleeping")

    yearly_waste = (v1 * 550) + (v2 * 250) + (v3 * 400) + (v4 * 180)
    st.metric("💸 Money Wasted While You Sleep", f"₹{yearly_waste} / year")
    if yearly_waste > 0:
        st.info("Flipping off wall switches before bed saves this money for free!")
      
