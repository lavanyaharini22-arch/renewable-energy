import plotly.graph_objects as go
import streamlit as st

from utils.layout import page_shell
from utils.mock_data import feature_importance
from utils.styling import PALETTE, brand_header, hero_bg_style

page_shell("Explainable AI", "\U0001f9e0")
brand_header("Explainable AI")

fi = feature_importance()

left, right = st.columns([1.2, 1], gap="large")

with left:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("##### Feature Importance")
    fig = go.Figure(go.Bar(
        x=fi["importance"], y=fi["feature"], orientation="h",
        marker=dict(
            color=fi["importance"],
            colorscale=[[0, PALETTE["royal_violet"]], [1, PALETTE["bright_purple"]]],
        ),
        text=[f"{v:.0%}" for v in fi["importance"]], textposition="outside",
    ))
    fig.update_layout(
        template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=30, t=10, b=10), height=340, font=dict(color=PALETTE["light_lav"]),
        xaxis=dict(range=[0, max(fi["importance"]) * 1.3], title="Relative Importance"),
        yaxis=dict(autorange="reversed"),
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(
        f"""
        <div style="{hero_bg_style('ai_neural_network.png', opacity=0.92)}
            border-radius:18px; min-height:220px;"></div>
        """,
        unsafe_allow_html=True,
    )

with right:
    st.markdown(
        """
        <div class="glass-card glass-card-glow">
            <div class="metric-label">Why did the model make this prediction?</div>
            <p style="margin-top:0.6rem;line-height:1.6;color:#F8FAFC;">
                For the current forecast window, <b>solar irradiance</b> was the dominant driver
                (34% attribution), consistent with clear midday skies. <b>Wind speed</b> contributed
                27%, reflecting steady 6&ndash;8 m/s conditions. Temperature and cloud cover played
                secondary roles, nudging the prediction slightly downward due to rising cloud cover
                in the last hour. The Physics-Informed layer confirmed the prediction stays within
                2.1% of the theoretical P&asymp;G&times;A&times;&eta; ceiling, indicating a
                high-confidence, physically consistent forecast.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("##### Local Attribution (this forecast)")
    st.dataframe(fi.rename(columns={"feature": "Feature", "importance": "Attribution"}), use_container_width=True, hide_index=True)
    st.markdown("</div>", unsafe_allow_html=True)
