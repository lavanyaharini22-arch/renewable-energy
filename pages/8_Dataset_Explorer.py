import plotly.graph_objects as go
import streamlit as st

from utils.layout import page_shell
from utils.mock_data import correlation_matrix, dataset_preview, generate_energy_timeseries
from utils.styling import PALETTE, brand_header

page_shell("Dataset Explorer", "\U0001f5c3\ufe0f")
brand_header("Dataset Explorer")

df = generate_energy_timeseries(days=30)

c1, c2, c3, c4 = st.columns(4)
c1.markdown(f'<div class="glass-card"><div class="metric-label">Total Records</div><div class="metric-value">{len(df):,}</div></div>', unsafe_allow_html=True)
c2.markdown(f'<div class="glass-card"><div class="metric-label">Features</div><div class="metric-value">{df.shape[1]-1}</div></div>', unsafe_allow_html=True)
c3.markdown(f'<div class="glass-card"><div class="metric-label">Date Range</div><div class="metric-value" style="font-size:1.1rem;">{df["timestamp"].min().date()} \u2192 {df["timestamp"].max().date()}</div></div>', unsafe_allow_html=True)
c4.markdown('<div class="glass-card"><div class="metric-label">Missing Values</div><div class="metric-value">0</div></div>', unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs(["Data Preview", "Statistics", "Correlation Matrix", "Distributions"])

with tab1:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.dataframe(dataset_preview(df, 15), use_container_width=True, hide_index=True)
    st.markdown("</div>", unsafe_allow_html=True)

with tab2:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.dataframe(df.describe().round(2), use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

with tab3:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    corr = correlation_matrix(df)
    fig = go.Figure(data=go.Heatmap(
        z=corr.values, x=corr.columns, y=corr.columns,
        colorscale=[[0, "#211638"], [0.5, PALETTE["royal_violet"]], [1, PALETTE["bright_purple"]]],
        zmin=-1, zmax=1, text=corr.values, texttemplate="%{text:.2f}",
    ))
    fig.update_layout(
        template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=10, b=10), height=420, font=dict(color=PALETTE["light_lav"]),
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

with tab4:
    feat = st.selectbox("Feature", ["solar_kw", "wind_kw", "temperature_c", "irradiance_wm2", "wind_speed_ms", "cloud_cover_pct"])
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    fig2 = go.Figure(data=[go.Histogram(x=df[feat], marker_color=PALETTE["electric_violet"], nbinsx=30)])
    fig2.update_layout(
        template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=10, b=10), height=340, font=dict(color=PALETTE["light_lav"]),
        xaxis_title=feat,
    )
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    fig3 = go.Figure(data=go.Scatter(x=df["timestamp"], y=df[feat], mode="lines", line=dict(color=PALETTE["lavender"], width=1.5)))
    fig3.update_layout(
        template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=10, b=10), height=260, font=dict(color=PALETTE["light_lav"]),
    )
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)
