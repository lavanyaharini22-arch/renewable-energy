"""
Lightweight local authentication for demo purposes.

Users are stored in a local JSON file (assets/users.json). Passwords are
hashed with salted SHA-256. This is intended for a project demo / viva,
not production use.
"""
import hashlib
import json
import os
import secrets

import streamlit as st

USERS_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "users.json")


def _load_users() -> dict:
    if not os.path.exists(USERS_PATH):
        return {}
    with open(USERS_PATH, "r") as f:
        return json.load(f)


def _save_users(users: dict):
    os.makedirs(os.path.dirname(USERS_PATH), exist_ok=True)
    with open(USERS_PATH, "w") as f:
        json.dump(users, f, indent=2)


def _hash_password(password: str, salt: str) -> str:
    return hashlib.sha256((salt + password).encode()).hexdigest()


def register_user(full_name: str, email: str, password: str) -> tuple:
    users = _load_users()
    email_key = email.strip().lower()
    if not full_name or not email_key or not password:
        return False, "All fields are required."
    if email_key in users:
        return False, "An account with this email already exists."
    salt = secrets.token_hex(8)
    users[email_key] = {
        "full_name": full_name.strip(),
        "salt": salt,
        "hash": _hash_password(password, salt),
    }
    _save_users(users)
    return True, "Account created successfully. You can now log in."


def authenticate(email: str, password: str) -> tuple:
    users = _load_users()
    email_key = email.strip().lower()

    # Convenience demo account, always available
    if email_key == "demo@renewai.ai" and password == "demo1234":
        return True, "Demo User"

    user = users.get(email_key)
    if not user:
        return False, None
    if _hash_password(password, user["salt"]) == user["hash"]:
        return True, user["full_name"]
    return False, None


def is_authenticated() -> bool:
    return st.session_state.get("authenticated", False)


def login(full_name: str, email: str):
    st.session_state["authenticated"] = True
    st.session_state["user_name"] = full_name
    st.session_state["user_email"] = email


def logout():
    for key in ("authenticated", "user_name", "user_email"):
        st.session_state.pop(key, None)


def require_login():
    """Call at the top of every protected page."""
    if not is_authenticated():
        st.switch_page("app.py")
