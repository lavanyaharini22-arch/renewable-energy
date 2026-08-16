import numpy as np
import plotly.graph_objects as go
import streamlit as st

from utils.layout import page_shell
from utils.mock_data import generate_energy_timeseries
from utils.styling import PALETTE, brand_header, hero_bg_style

page_shell("Physics-Informed Analysis", "\U0001f52c")
brand_header("Physics-Informed Analysis")

df = generate_energy_timeseries(days=7)

left, right = st.columns([1, 1.4], gap="large")

with left:
    st.markdown(
        f"""
        <div style="{hero_bg_style('pinn_physics.png', opacity=0.9)}
            border-radius:18px; min-height:300px; margin-bottom:1rem;"></div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="glass-card">
            <div class="metric-label">Solar Power Relationship</div>
            <div style="font-family:'Space Grotesk',sans-serif;font-size:1.3rem;margin:0.4rem 0;">P &asymp; G &times; A &times; &eta;</div>
            <div style="color:#A78BFA;font-size:0.82rem;">Irradiance &times; Area &times; Panel Efficiency</div>
        </div>
        <div class="glass-card">
            <div class="metric-label">Wind Power Relationship</div>
            <div style="font-family:'Space Grotesk',sans-serif;font-size:1.3rem;margin:0.4rem 0;">P &prop; &rho; &middot; A &middot; v&sup3;</div>
            <div style="color:#A78BFA;font-size:0.82rem;">Air Density &times; Swept Area &times; Wind Speed&sup3;</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with right:
    m1, m2, m3 = st.columns(3)
    m1.markdown('<div class="glass-card"><div class="metric-label">Physics Loss</div><div class="metric-value">0.0138</div></div>', unsafe_allow_html=True)
    m2.markdown('<div class="glass-card"><div class="metric-label">Physics Residual</div><div class="metric-value">0.041</div></div>', unsafe_allow_html=True)
    m3.markdown('<div class="glass-card glass-card-glow"><div class="metric-label">Consistency Score</div><div class="metric-value">96.4%</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("##### Predicted vs Physics-Expected Output (Solar)")
    plot_df = df.tail(72)
    efficiency = 0.19
    area = 2600  # m^2 equivalent
    physics_expected = plot_df["irradiance_wm2"] * area * efficiency / 1000
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=plot_df["timestamp"], y=plot_df["solar_kw"], name="Model Output", line=dict(color=PALETTE["bright_purple"], width=2)))
    fig.add_trace(go.Scatter(x=plot_df["timestamp"], y=physics_expected, name="Physics Expected (P\u2248G\u00d7A\u00d7\u03b7)", line=dict(color=PALETTE["lavender"], width=2, dash="dot")))
    fig.update_layout(
        template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=10, b=10), height=320, font=dict(color=PALETTE["light_lav"]),
        legend=dict(orientation="h", y=1.12),
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("##### Physics Residual Distribution")
    residual = plot_df["solar_kw"] - physics_expected
    fig2 = go.Figure(data=[go.Histogram(x=residual, marker_color=PALETTE["electric_violet"], nbinsx=24)])
    fig2.update_layout(
        template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=10, b=10), height=240, font=dict(color=PALETTE["light_lav"]),
        xaxis_title="Residual (kW)",
    )
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)
