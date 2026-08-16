import plotly.graph_objects as go
import streamlit as st

from utils.layout import page_shell
from utils.mock_data import generate_anomalies, generate_energy_timeseries
from utils.styling import PALETTE, brand_header, hero_bg_style

page_shell("Anomaly Detection", "\U0001f6a8")
brand_header("Anomaly Detection")

df = generate_energy_timeseries(days=14)
anomalies = generate_anomalies(df)

st.markdown(
    f"""
    <div style="{hero_bg_style('smart_grid.png', opacity=0.85)}
        border-radius:18px; padding:1.6rem 2rem; min-height:180px; display:flex; align-items:center;">
        <div style="color:{PALETTE['light_lav']};font-size:1rem;max-width:640px;">
            Real-time monitoring of physics and prediction residuals across the energy grid.
            Anomalies are scored by combining physics-consistency violations with statistical
            prediction error.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.markdown("<div style='margin-top:1rem;'></div>", unsafe_allow_html=True)

sev_colors = {"Normal": PALETTE["green"], "Warning": PALETTE["amber"], "Critical": PALETTE["red"]}

c1, c2, c3 = st.columns(3)
for col, sev in zip([c1, c2, c3], ["Normal", "Warning", "Critical"]):
    count = (anomalies["severity"] == sev).sum()
    col.markdown(
        f"""
        <div class="glass-card">
            <div class="metric-label">{sev}</div>
            <div class="metric-value" style="color:{sev_colors[sev]};">{count}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown("##### Anomaly Timeline")
fig = go.Figure()
for sev in ["Normal", "Warning", "Critical"]:
    sub = anomalies[anomalies["severity"] == sev]
    fig.add_trace(go.Scatter(
        x=sub["timestamp"], y=sub["anomaly_score"], mode="markers", name=sev,
        marker=dict(size=14, color=sev_colors[sev], line=dict(width=1, color="white")),
    ))
fig.update_layout(
    template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    margin=dict(l=10, r=10, t=10, b=10), height=320, font=dict(color=PALETTE["light_lav"]),
    yaxis=dict(title="Anomaly Score", range=[0, 1]), legend=dict(orientation="h", y=1.12),
)
st.plotly_chart(fig, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown("##### Flagged Events")
display = anomalies.copy()
display["timestamp"] = display["timestamp"].dt.strftime("%Y-%m-%d %H:%M")
st.dataframe(
    display[["timestamp", "sensor", "anomaly_score", "physics_residual", "prediction_residual", "severity"]],
    use_container_width=True, hide_index=True,
)
st.markdown("</div>", unsafe_allow_html=True)
