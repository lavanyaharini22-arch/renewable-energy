import plotly.graph_objects as go
import streamlit as st

from utils.layout import page_shell
from utils.mock_data import generate_energy_timeseries
from utils.styling import PALETTE, brand_header, hero_bg_style

page_shell("Dashboard", "\U0001f4ca")
brand_header()

df = generate_energy_timeseries(days=14)
latest = df.iloc[-1]
prev = df.iloc[-25] if len(df) > 25 else df.iloc[0]

# ---------------------------------------------------------------- hero
st.markdown(
    f"""
    <div style="{hero_bg_style('dashboard_energy.png', opacity=0.82)}
        border-radius:20px; padding:2.6rem 2.8rem; margin-bottom:1.4rem; min-height: 260px;
        display:flex; align-items:center;">
        <div style="max-width:560px;">
            <div style="font-family:'Space Grotesk',sans-serif;font-size:2rem;font-weight:700;color:{PALETTE['white']};">
                Renewable Energy Intelligence
            </div>
            <div style="color:{PALETTE['light_lav']};font-size:1rem;margin-top:0.5rem;">
                Forecast energy production using Transformer-based Deep Learning
                fused with Physics-Informed Neural Networks.
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- metrics
c1, c2, c3, c4 = st.columns(4)
metrics = [
    (c1, "Current Output", f"{latest['actual_kw']:.0f} kW", latest["actual_kw"] - prev["actual_kw"]),
    (c2, "Solar Contribution", f"{latest['solar_kw']:.0f} kW", latest["solar_kw"] - prev["solar_kw"]),
    (c3, "Wind Contribution", f"{latest['wind_kw']:.0f} kW", latest["wind_kw"] - prev["wind_kw"]),
    (c4, "Forecast Confidence", f"{latest['confidence_pct']:.1f}%", latest["confidence_pct"] - prev["confidence_pct"]),
]
for col, label, value, delta in metrics:
    with col:
        arrow = "\u25b2" if delta >= 0 else "\u25bc"
        cls = "metric-delta-up" if delta >= 0 else "metric-delta-down"
        st.markdown(
            f"""
            <div class="glass-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
                <div class="{cls}">{arrow} {abs(delta):.1f} vs 24h ago</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("<div style='margin-top:0.4rem;'></div>", unsafe_allow_html=True)

# ---------------------------------------------------------------- chart
left, right = st.columns([2, 1])
with left:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("##### Actual vs Predicted Output \u00b7 Last 72 Hours")
    plot_df = df.tail(72)
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=plot_df["timestamp"], y=plot_df["actual_kw"], name="Actual", line=dict(color=PALETTE["lavender"], width=2)))
    fig.add_trace(go.Scatter(x=plot_df["timestamp"], y=plot_df["predicted_kw"], name="Predicted", line=dict(color=PALETTE["bright_purple"], width=2, dash="dot")))
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=10, b=10),
        height=340,
        legend=dict(orientation="h", y=1.1),
        font=dict(color=PALETTE["light_lav"]),
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

with right:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("##### Source Mix (24h)")
    day = df.tail(24)
    fig2 = go.Figure(
        data=[
            go.Pie(
                labels=["Solar", "Wind"],
                values=[day["solar_kw"].sum(), day["wind_kw"].sum()],
                hole=0.62,
                marker=dict(colors=[PALETTE["bright_purple"], PALETTE["electric_violet"]]),
                textfont=dict(color=PALETTE["white"]),
            )
        ]
    )
    fig2.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=10, b=10),
        height=300,
        showlegend=True,
        legend=dict(orientation="h", y=-0.1),
        font=dict(color=PALETTE["light_lav"]),
    )
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown("##### Quick Navigation")
n1, n2, n3, n4, n5, n6 = st.columns(6)
links = [
    (n1, "pages/2_Overview.py", "Overview"),
    (n2, "pages/3_Forecasting.py", "Forecasting"),
    (n3, "pages/4_Anomaly_Detection.py", "Anomalies"),
    (n4, "pages/5_Physics_Informed_Analysis.py", "Physics"),
    (n5, "pages/9_Model_Performance.py", "Models"),
    (n6, "pages/10_System_Monitoring.py", "Monitoring"),
]
for col, target, label in links:
    with col:
        st.page_link(target, label=label, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)
