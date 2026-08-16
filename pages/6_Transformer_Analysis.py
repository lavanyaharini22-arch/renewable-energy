import numpy as np
import plotly.graph_objects as go
import streamlit as st

from utils.layout import page_shell
from utils.styling import PALETTE, brand_header, hero_bg_style

page_shell("Transformer Analysis", "\U0001f9e9")
brand_header("Transformer Analysis")

left, right = st.columns([1, 1.3], gap="large")

with left:
    st.markdown(
        f"""
        <div style="{hero_bg_style('transformer.png', opacity=0.95)}
            border-radius:18px; min-height:640px;"></div>
        """,
        unsafe_allow_html=True,
    )

with right:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("##### Architecture Pipeline")
    st.write(
        """
        1. **Input Time Series** \u2014 sliding windows of solar/wind/weather features
        2. **Embedding** \u2014 projects raw features into a learned latent space
        3. **Positional Encoding** \u2014 injects temporal order information
        4. **Multi-Head Attention** \u2014 learns which past timesteps matter most
        5. **Transformer Encoder** \u2014 stacks attention + feed-forward blocks
        6. **PINN Physics Layer** \u2014 constrains outputs to obey energy-conversion physics
        7. **Prediction** \u2014 final energy output forecast with confidence
        """
    )
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("##### Attention Weight Heatmap (illustrative)")
    rng = np.random.default_rng(3)
    heads = 6
    steps = 24
    base = np.abs(rng.normal(0.3, 0.15, (heads, steps)))
    base[:, -6:] += 0.35  # recent timesteps matter more
    fig = go.Figure(data=go.Heatmap(
        z=base, colorscale=[[0, PALETTE["bg3"]], [0.5, PALETTE["royal_violet"]], [1, PALETTE["bright_purple"]]],
        x=[f"t-{steps-i}" for i in range(steps)], y=[f"Head {i+1}" for i in range(heads)],
    ))
    fig.update_layout(
        template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=10, b=10), height=280, font=dict(color=PALETTE["light_lav"]),
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    m1, m2, m3 = st.columns(3)
    m1.markdown('<div class="glass-card"><div class="metric-label">Attention Heads</div><div class="metric-value">6</div></div>', unsafe_allow_html=True)
    m2.markdown('<div class="glass-card"><div class="metric-label">Encoder Layers</div><div class="metric-value">4</div></div>', unsafe_allow_html=True)
    m3.markdown('<div class="glass-card"><div class="metric-label">Context Window</div><div class="metric-value">168h</div></div>', unsafe_allow_html=True)
