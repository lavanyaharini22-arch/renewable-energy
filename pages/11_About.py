import streamlit as st

from utils.layout import page_shell
from utils.styling import brand_header, hero_bg_style

page_shell("About", "\u2139\ufe0f")
brand_header("About RENEWAI")

st.markdown(
    f"""
    <div style="{hero_bg_style('renewable_hero.png', opacity=0.85)}
        border-radius:20px; padding:2.4rem 2.6rem; min-height:260px; display:flex; align-items:center; margin-bottom:1.2rem;">
        <div style="max-width:600px;">
            <div style="font-family:'Space Grotesk',sans-serif;font-size:1.9rem;font-weight:700;color:#F8FAFC;">
                Renewable Energy &times; Deep Learning &times; PINN &times; Transformer &times; Anomaly Detection
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown("##### Project Summary")
st.write(
    """
    **RENEWAI** is a physics-informed renewable energy intelligence platform that forecasts
    solar and wind power production, monitors the grid for anomalies, and explains its own
    predictions.

    The core forecasting engine is a **Hybrid PINN + Transformer** model: a Transformer encoder
    with multi-head self-attention captures long-range temporal dependencies in weather and
    sensor data, while a **Physics-Informed Neural Network (PINN)** layer constrains predictions
    to remain consistent with the governing equations of solar (P \u2248 G\u00d7A\u00d7\u03b7) and wind
    (P \u221d \u03c1Av\u00b3) power generation. This fusion improves both accuracy and physical
    plausibility compared to purely data-driven baselines.
    """
)
st.markdown("</div>", unsafe_allow_html=True)

c1, c2 = st.columns(2)
with c1:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("##### Core Capabilities")
    st.write(
        """
        - Multi-horizon solar & wind energy forecasting
        - Physics-consistency scoring and residual analysis
        - Real-time anomaly detection across grid sensors
        - Explainable AI with per-forecast feature attribution
        - Model comparison: Baseline, Transformer, PINN, Hybrid
        - Live system monitoring / control-center view
        """
    )
    st.markdown("</div>", unsafe_allow_html=True)

with c2:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("##### Tech Stack")
    st.write(
        """
        - **Frontend:** Streamlit, custom violet glassmorphism theme
        - **Visualization:** Plotly
        - **Modeling (conceptual):** PyTorch-style Transformer + PINN
        - **Data:** Time-series solar/wind/weather telemetry
        - **Assets:** Fully local, offline-capable illustrations
        """
    )
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown("##### Suitable For")
st.write("B.Tech final-year project demonstration \u00b7 Deep Learning project presentation \u00b7 Project review / viva \u00b7 Hackathon demo \u00b7 Portfolio \u00b7 GitHub showcase")
st.markdown("</div>", unsafe_allow_html=True)
