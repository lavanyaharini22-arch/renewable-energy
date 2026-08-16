import streamlit as st

from utils.auth import authenticate, is_authenticated, login, register_user
from utils.styling import PALETTE, hero_bg_style, image_to_base64, inject_global_css

st.set_page_config(
    page_title="RENEWAI \u00b7 Physics-Informed Renewable Intelligence",
    page_icon="\u26a1",
    layout="wide",
    initial_sidebar_state="collapsed",
)

inject_global_css()

# Hide sidebar entirely on the auth screen
st.markdown(
    """
    <style>
    section[data-testid="stSidebar"] {display: none;}
    div[data-testid="stAppViewBlockContainer"] {padding-top: 0rem; max-width: 100%;}
    </style>
    """,
    unsafe_allow_html=True,
)

if is_authenticated():
    st.switch_page("pages/1_Dashboard.py")

if "auth_mode" not in st.session_state:
    st.session_state["auth_mode"] = "login"

left, right = st.columns([1.1, 1], gap="large")

with left:
    hero_img = "login_renewable.png" if st.session_state["auth_mode"] == "login" else "registration_renewable.png"
    b64 = image_to_base64(hero_img)
    st.markdown(
        f"""
        <div style="
            {hero_bg_style(hero_img, opacity=0.88)}
            height: 92vh; border-radius: 0 24px 24px 0;
            display:flex; flex-direction:column; justify-content:flex-end;
            padding: 3rem; position:relative; overflow:hidden;">
            <div style="position:absolute;inset:0;background:linear-gradient(180deg, rgba(76,29,149,0.15), rgba(11,7,18,0.55));"></div>
            <div style="position:relative;z-index:2;">
                <div style="font-family:'Space Grotesk',sans-serif;font-size:2.4rem;font-weight:700;color:{PALETTE['white']};">
                    Renewable Energy Intelligence
                </div>
                <div style="color:{PALETTE['light_lav']};font-size:1.05rem;max-width:480px;margin-top:0.6rem;">
                    Forecast solar and wind production using Transformer-based deep learning
                    fused with Physics-Informed Neural Networks &mdash; monitored, explainable, and anomaly-aware.
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with right:
    st.markdown("<div style='height:6vh;'></div>", unsafe_allow_html=True)
    inner_l, inner_c, inner_r = st.columns([0.08, 1, 0.08])
    with inner_c:
        st.markdown(
            f"""
            <div class="brand-title" style="font-size:2.3rem;">RENEWAI</div>
            <div class="brand-subtitle" style="margin-bottom:1.4rem;">Physics-Informed Renewable Intelligence</div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown('<div class="glass-card glass-card-glow">', unsafe_allow_html=True)

        if st.session_state["auth_mode"] == "login":
            st.markdown("#### Welcome back")
            st.caption("Sign in to access your renewable energy intelligence dashboard.")

            with st.form("login_form", clear_on_submit=False):
                email = st.text_input("Email", placeholder="you@company.com")
                password = st.text_input("Password", type="password", placeholder="\u2022\u2022\u2022\u2022\u2022\u2022\u2022\u2022")
                submitted = st.form_submit_button("Login", use_container_width=True)

            if submitted:
                ok, name = authenticate(email, password)
                if ok:
                    login(name, email)
                    st.success(f"Welcome, {name}. Redirecting to dashboard\u2026")
                    st.switch_page("pages/1_Dashboard.py")
                else:
                    st.error("Invalid email or password.")

            st.caption("Demo account: **demo@renewai.ai** / **demo1234**")

            st.markdown("<div style='margin-top:0.8rem;'></div>", unsafe_allow_html=True)
            if st.button("Create Account", use_container_width=True, type="secondary"):
                st.session_state["auth_mode"] = "register"
                st.rerun()

        else:
            st.markdown("#### Create your account")
            st.caption("Join RENEWAI to start forecasting with physics-informed AI.")

            with st.form("register_form", clear_on_submit=False):
                full_name = st.text_input("Full Name", placeholder="Ada Lovelace")
                email_r = st.text_input("Email", placeholder="you@company.com")
                pw1 = st.text_input("Password", type="password")
                pw2 = st.text_input("Confirm Password", type="password")
                submitted_r = st.form_submit_button("Register", use_container_width=True)

            if submitted_r:
                if pw1 != pw2:
                    st.error("Passwords do not match.")
                elif len(pw1) < 6:
                    st.error("Password must be at least 6 characters.")
                else:
                    ok, msg = register_user(full_name, email_r, pw1)
                    if ok:
                        st.success(msg)
                        st.session_state["auth_mode"] = "login"
                        st.rerun()
                    else:
                        st.error(msg)

            st.markdown("<div style='margin-top:0.4rem;'></div>", unsafe_allow_html=True)
            if st.button("Already have an account? Login", use_container_width=True, type="secondary"):
                st.session_state["auth_mode"] = "login"
                st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)
