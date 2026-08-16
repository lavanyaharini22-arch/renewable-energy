import plotly.graph_objects as go
import streamlit as st

from utils.layout import page_shell
from utils.mock_data import generate_energy_timeseries
from utils.styling import PALETTE, brand_header, hero_bg_style

page_shell("Forecasting", "\U0001f4c8")
brand_header("Energy Forecasting")

df = generate_energy_timeseries(days=14)

left, right = st.columns([1, 1.6], gap="large")

with left:
    st.markdown(
        f"""
        <div style="{hero_bg_style('solar_energy.png', opacity=0.9)}
            border-radius:18px; min-height:420px;"></div>
        """,
        unsafe_allow_html=True,
    )
    horizon = st.select_slider("Forecast horizon", options=["24h", "48h", "72h", "7d"], value="72h")

with right:
    hours_map = {"24h": 24, "48h": 48, "72h": 72, "7d": 168}
    plot_df = df.tail(hours_map[horizon])

    latest = df.iloc[-1]
    m1, m2, m3 = st.columns(3)
    m1.markdown(f'<div class="glass-card"><div class="metric-label">Actual Energy</div><div class="metric-value">{latest["actual_kw"]:.0f} kW</div></div>', unsafe_allow_html=True)
    m2.markdown(f'<div class="glass-card glass-card-glow"><div class="metric-label">Predicted Energy</div><div class="metric-value">{latest["predicted_kw"]:.0f} kW</div></div>', unsafe_allow_html=True)
    m3.markdown(f'<div class="glass-card"><div class="metric-label">Forecast Confidence</div><div class="metric-value">{latest["confidence_pct"]:.1f}%</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=plot_df["timestamp"], y=plot_df["actual_kw"], name="Actual Energy",
        line=dict(color=PALETTE["lavender"], width=2),
    ))
    fig.add_trace(go.Scatter(
        x=plot_df["timestamp"], y=plot_df["predicted_kw"], name="Predicted Energy",
        line=dict(color=PALETTE["bright_purple"], width=2, dash="dot"),
    ))
    upper = plot_df["predicted_kw"] * (1 + (100 - plot_df["confidence_pct"]) / 400)
    lower = plot_df["predicted_kw"] * (1 - (100 - plot_df["confidence_pct"]) / 400)
    fig.add_trace(go.Scatter(x=plot_df["timestamp"], y=upper, line=dict(width=0), showlegend=False, hoverinfo="skip"))
    fig.add_trace(go.Scatter(
        x=plot_df["timestamp"], y=lower, fill="tonexty", fillcolor="rgba(139,92,246,0.18)",
        line=dict(width=0), name="Confidence Band", hoverinfo="skip",
    ))
    fig.update_layout(
        template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=30, b=10), height=380,
        legend=dict(orientation="h", y=1.12), font=dict(color=PALETTE["light_lav"]),
        title=dict(text=f"Actual vs Predicted \u00b7 {horizon} horizon", font=dict(size=14)),
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown("##### Forecast Confidence Trend")
fig3 = go.Figure()
fig3.add_trace(go.Bar(x=plot_df["timestamp"], y=plot_df["confidence_pct"], marker_color=PALETTE["electric_violet"]))
fig3.update_layout(
    template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    margin=dict(l=10, r=10, t=10, b=10), height=220, font=dict(color=PALETTE["light_lav"]),
    yaxis=dict(range=[0, 100], title="Confidence %"),
)
st.plotly_chart(fig3, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)
