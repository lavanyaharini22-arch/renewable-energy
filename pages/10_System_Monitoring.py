import streamlit as st

from utils.layout import page_shell
from utils.mock_data import system_status
from utils.styling import brand_header, hero_bg_style, status_dot

page_shell("System Monitoring", "\U0001f5a5\ufe0f")
brand_header("System Monitoring")

st.markdown(
    f"""
    <div style="{hero_bg_style('smart_grid.png', opacity=0.85)}
        border-radius:18px; padding:1.6rem 2rem; min-height:160px; display:flex; align-items:center; margin-bottom:1rem;">
        <div style="color:#DDD6FE;font-size:1rem;">
            Live status of the RENEWAI control center \u2014 model serving, data pipelines, and the
            anomaly / physics engines that keep forecasts trustworthy.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

statuses = system_status()
cols = st.columns(3)
for i, s in enumerate(statuses):
    with cols[i % 3]:
        st.markdown(
            f"""
            <div class="glass-card" style="min-height:130px;">
                <div class="metric-label">{s['name']}</div>
                <div style="margin:0.5rem 0 0.3rem 0;">{status_dot(s['status'])}</div>
                <div style="color:#A78BFA;font-size:0.82rem;">{s['detail']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown("##### Event Log")
log = [
    ("12:41:02", "INFO", "Prediction engine served forecast batch #4821 (42ms)"),
    ("12:38:55", "WARNING", "Anomaly score elevated on Wind Turbine 7 (0.52)"),
    ("12:20:10", "INFO", "Dataset sync completed \u2014 18,420 records"),
    ("11:58:44", "INFO", "Hybrid PINN+Transformer model reloaded (v2.3)"),
    ("11:40:12", "WARNING", "Cloud cover sensor 2 reporting intermittent gaps"),
    ("11:02:37", "INFO", "Nightly training run completed \u2014 val loss 0.0138"),
]
for t, level, msg in log:
    color = "#F59E0B" if level == "WARNING" else "#A78BFA"
    st.markdown(
        f"<div style='font-family:monospace;font-size:0.85rem;padding:4px 0;color:{color};'>"
        f"[{t}] <b>{level}</b> &mdash; <span style='color:#F8FAFC;'>{msg}</span></div>",
        unsafe_allow_html=True,
    )
st.markdown("</div>", unsafe_allow_html=True)
