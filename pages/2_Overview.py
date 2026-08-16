import streamlit as st

from utils.layout import page_shell
from utils.mock_data import generate_energy_timeseries
from utils.styling import brand_header

page_shell("Overview", "\U0001f31e")
brand_header("System Overview")

df = generate_energy_timeseries(days=7)
latest = df.iloc[-1]

cards = [
    ("\u2600\ufe0f", "Solar Energy", f"{latest['solar_kw']:.0f} kW", "Current solar array output"),
    ("\U0001f32c\ufe0f", "Wind Energy", f"{latest['wind_kw']:.0f} kW", "Current wind farm output"),
    ("\u26a1", "Power Output", f"{latest['actual_kw']:.0f} kW", "Combined grid output"),
    ("\U0001f9e0", "AI Prediction", f"{latest['predicted_kw']:.0f} kW", "Hybrid model forecast"),
    ("\U0001f52c", "Physics Consistency", "96.4%", "PINN residual within tolerance"),
    ("\U0001f6a8", "Anomaly Detection", "2 active", "Warnings under review"),
]

cols = st.columns(3)
for i, (icon, title, value, desc) in enumerate(cards):
    with cols[i % 3]:
        st.markdown(
            f"""
            <div class="glass-card" style="min-height:150px;">
                <div style="font-size:1.6rem;">{icon}</div>
                <div class="metric-label" style="margin-top:0.4rem;">{title}</div>
                <div class="metric-value">{value}</div>
                <div style="color:#A78BFA;font-size:0.82rem;margin-top:0.2rem;">{desc}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown("##### How RENEWAI Works")
st.write(
    """
1. **Sensor ingestion** \u2014 IoT sensors stream solar irradiance, wind speed, temperature, and cloud cover in real time.
2. **Hybrid forecasting** \u2014 a Transformer encoder captures temporal patterns while a Physics-Informed Neural Network (PINN)
   layer enforces energy-conversion physics (P \u2248 G\u00d7A\u00d7\u03b7 for solar, P \u221d \u03c1Av\u00b3 for wind).
3. **Anomaly monitoring** \u2014 residuals between physics expectations and model predictions flag sensor faults or equipment issues early.
4. **Explainability** \u2014 feature attribution shows which signals drove each forecast, keeping the system auditable.
    """
)
st.markdown("</div>", unsafe_allow_html=True)
