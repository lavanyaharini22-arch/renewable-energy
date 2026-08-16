import plotly.graph_objects as go
import streamlit as st

from utils.layout import page_shell
from utils.mock_data import model_performance_table
from utils.styling import PALETTE, brand_header

page_shell("Model Performance", "\U0001f3c6")
brand_header("Model Performance")

perf = model_performance_table()

cols = st.columns(4)
for i, row in perf.iterrows():
    is_hybrid = "Hybrid" in row["Model"]
    with cols[i]:
        glow = "glass-card-glow" if is_hybrid else ""
        badge = '<div class="badge" style="margin-top:0.4rem;">PROPOSED MODEL</div>' if is_hybrid else ""
        st.markdown(
            f"""
            <div class="glass-card {glow}" style="min-height:230px;">
                <div class="metric-label">{row['Model']}</div>
                {badge}
                <div style="margin-top:0.7rem;font-size:0.85rem;line-height:1.9;color:#DDD6FE;">
                    MAE &nbsp;&nbsp;<b style="float:right;">{row['MAE']}</b><br/>
                    RMSE &nbsp;<b style="float:right;">{row['RMSE']}</b><br/>
                    R&sup2; &nbsp;&nbsp;&nbsp;<b style="float:right;">{row['R2']}</b><br/>
                    MAPE &nbsp;<b style="float:right;">{row['MAPE']}%</b><br/>
                    F1 &nbsp;&nbsp;&nbsp;&nbsp;<b style="float:right;">{row['F1']}</b>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown("##### Error Metrics Comparison (lower is better)")
fig = go.Figure()
fig.add_trace(go.Bar(name="MAE", x=perf["Model"], y=perf["MAE"], marker_color=PALETTE["royal_violet"]))
fig.add_trace(go.Bar(name="RMSE", x=perf["Model"], y=perf["RMSE"], marker_color=PALETTE["bright_purple"]))
fig.update_layout(
    template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    barmode="group", margin=dict(l=10, r=10, t=10, b=10), height=340, font=dict(color=PALETTE["light_lav"]),
    legend=dict(orientation="h", y=1.12),
)
st.plotly_chart(fig, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

c1, c2 = st.columns(2)
with c1:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("##### R\u00b2 Score by Model")
    fig2 = go.Figure(go.Bar(x=perf["Model"], y=perf["R2"], marker_color=PALETTE["electric_violet"]))
    fig2.update_layout(
        template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=10, b=10), height=300, font=dict(color=PALETTE["light_lav"]),
        yaxis=dict(range=[0, 1]),
    )
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

with c2:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("##### Precision / Recall / F1")
    fig3 = go.Figure()
    for metric, color in zip(["Precision", "Recall", "F1"], [PALETTE["lavender"], PALETTE["bright_purple"], PALETTE["royal_violet"]]):
        fig3.add_trace(go.Bar(name=metric, x=perf["Model"], y=perf[metric], marker_color=color))
    fig3.update_layout(
        template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        barmode="group", margin=dict(l=10, r=10, t=10, b=10), height=300, font=dict(color=PALETTE["light_lav"]),
        legend=dict(orientation="h", y=1.15),
    )
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)
