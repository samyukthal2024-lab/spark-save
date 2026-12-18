# ⚡ VoltWise: Smart Household Energy & Solar Predictor

**VoltWise** is an accessible, multi-language household electricity audit, billing simulator, and rooftop solar ROI web application built with **Python** and **Streamlit**. Designed for both everyday households and technical energy audits, it supports **7 Indian languages** (English, Kannada, Hindi, Tamil, Telugu, Malayalam, and Marathi) and works seamlessly across mobile and desktop browsers.

🔗 **Live Demo:** [VoltWise Web App](https://streamlit.app)

---

## ✨ Key Features

1. **📟 Live Meter Reading & 30-Day Bill Forecaster**
   - Enter previous and current electricity meter readings (`kWh`) to calculate real-time consumption, payable amounts, and end-of-month projections.
   - Tracks daily consumption pace and warns users before they cross the **200-unit free electricity threshold** (modeled on Karnataka's *Gruha Jyothi* scheme).

2. **🏠 1-Tap Home Presets & Appliance Load Profiler**
   - Instant one-tap profiles (**1 BHK**, **2 BHK**, **3 BHK + AC**) for non-technical users, plus individual appliance customization.
   - Models **Standby (Phantom) Power Waste** (`5%` parasitic load during idle hours when wall switches remain ON).

3. **💰 Progressive Slab Tariff Engine & Visual Analytics**
   - Calculates bills across tiered domestic tariff slabs (`₹4.75`, `₹6.50`, and `₹8.00/kWh`), fixed meter charges (`₹110`), and `9%` electricity duty.
   - Interactive **Plotly Donut Chart** breaking down energy share by appliance.

4. **💡 Personalized Smart Action Plan & Savings Simulator**
   - Automatically identifies the highest power-draining appliance, spots **₹0 bill opportunities** (`201–250 kWh`), and calculates exact monthly rupee savings for AC optimization (`24°C`), geyser shutoff, BLDC fan upgrades, and standby elimination.

5. **☀️ Rooftop Solar Sizing, CO₂ Impact & Report Export**
   - Recommends optimal rooftop solar capacity (`kW` at `120 kWh/kW/month`), post-subsidy installation cost (`₹55,000/kW`), payback period in years, and monthly CO₂ / tree-offset impact.
   - Generates downloadable **`.TXT` Energy Audit Reports**.

---

## 🛠️ Tech Stack

- **Frontend & Deployment:** Streamlit, Streamlit Community Cloud
- **Data Processing:** Python, Pandas
- **Data Visualization:** Plotly Express

---

## 💻 How to Run Locally on a Laptop

1. Clone or download this repository:
   ```bash
   git clone https://github.com
   cd voltwise-energy-predictor
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the application:
   ```bash
   streamlit run app.py
   ```
   
