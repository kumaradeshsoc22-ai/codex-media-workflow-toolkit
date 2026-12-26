"""Guard the whole workspace before rendering any controls or downloads."""
from time import time

import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError


def allowed(user, emails):
    email = user.get("email")
    expiry = user.get("exp")
    return (
        user.get("email_verified") is True
        and isinstance(email, str)
        and bool(email.strip())
        and isinstance(expiry, int)
        and expiry > time()
        and isinstance(emails, list)
        and email.strip().lower() in {
            item.strip().lower() for item in emails if isinstance(item, str)
        }
    )


def require_access():
    try:
        auth = st.secrets.get("auth", {})
        emails = st.secrets.get("access", {}).get("allowed_emails")
    except StreamlitSecretNotFoundError:
        auth, emails = {}, None

    required = ("client_id", "client_secret", "redirect_uri", "server_metadata_url")
    if (not isinstance(emails, list) or not emails
            or not all(auth.get(key) for key in required)
            or len(auth.get("cookie_secret", "")) < 32):
        st.error("Workspace locked. Complete the sign-in setup in the README.")
        st.stop()

    if not st.user.is_logged_in:
        st.title("Media Production Workflow Toolkit")
        if st.button("Sign in with Google"):
            st.login()
        st.stop()

    if st.sidebar.button("Sign out"):
        st.session_state.clear()
        st.logout()
        st.stop()

    if not allowed(st.user, emails):
        st.session_state.clear()
        st.error("Access denied or session expired. Sign out and try an approved account.")
        st.stop()
