import streamlit as st

from utils.auth import is_authenticated, logout
from utils.styling import inject_global_css


def page_shell(title: str, icon: str = "\u26a1"):
    """Call at the top of every protected page. Returns True if authenticated."""
    st.set_page_config(page_title=f"RENEWAI \u00b7 {title}", page_icon=icon, layout="wide")
    inject_global_css()

    if not is_authenticated():
        st.warning("Please log in to continue.")
        st.page_link("app.py", label="Go to Login", icon="\U0001f512")
        st.stop()

    with st.sidebar:
        st.markdown(
            """
            <div style="text-align:center;padding:0.6rem 0 1rem 0;">
                <div class="brand-title" style="font-size:1.5rem;">RENEWAI</div>
                <div class="brand-subtitle" style="font-size:0.72rem;">Renewable Intelligence Platform</div>
            </div>
            <hr class="gradient-divider" style="margin:0.4rem 0 1rem 0;"/>
            """,
            unsafe_allow_html=True,
        )
        name = st.session_state.get("user_name", "User")
        st.markdown(f"**Signed in as**  \n{name}")
        if st.button("Log out", use_container_width=True):
            logout()
            st.switch_page("app.py")
        st.markdown("<div style='margin-top:1rem;'></div>", unsafe_allow_html=True)

    return True
