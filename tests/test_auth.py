import unittest
from pathlib import Path
from time import time
from unittest.mock import patch

from streamlit.testing.v1 import AppTest


class Identity(dict):
    is_logged_in = True


class AccessTests(unittest.TestCase):
    def setUp(self):
        self.user = Identity(email="Crew@example.org", email_verified=True, exp=int(time()) + 600)
        self.settings = {
            "auth": dict(client_id="test", client_secret="test", cookie_secret="x" * 40,
                         redirect_uri="http://localhost:8501/oauth2callback",
                         server_metadata_url="https://accounts.google.com/.well-known/openid-configuration"),
            "access": {"allowed_emails": ["crew@example.org"]},
        }
        self.app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app.py"))

    def run_app(self):
        with patch("streamlit.user", self.user), patch("streamlit.secrets", self.settings):
            self.app.run()
        self.assertFalse(self.app.exception)

    def assert_locked(self):
        self.assertFalse(self.app.radio)
        self.assertFalse(self.app.download_button)

    def test_missing_settings(self):
        self.settings.clear()
        self.run_app()
        self.assert_locked()
        self.assertTrue(self.app.error)

    def test_signed_out(self):
        self.user.is_logged_in = False
        self.run_app()
        self.assert_locked()
        with patch("streamlit.login") as login:
            self.app.button[0].click()
            self.run_app()
            login.assert_called_once_with()
        self.assert_locked()

    def test_denied(self):
        for claims in (dict(email_verified=False), dict(email_verified="false"),
                       dict(email="other@example.org"), dict(exp=0), dict(exp=None), {}):
            with self.subTest(claims=claims):
                with patch.dict(self.user, claims, clear=not claims):
                    self.run_app()
                    self.assert_locked()
                    self.assertTrue(self.app.error)

    def test_authorized_then_revoked(self):
        self.run_app()
        self.app.radio[0].set_value("Production checklist")
        self.run_app()
        self.assertTrue(self.app.download_button)
        self.settings["access"]["allowed_emails"] = ["other@example.org"]
        self.run_app()
        self.assert_locked()

    def test_logout(self):
        self.run_app()
        self.app.session_state["schedule_rows"] = ["private"]
        with patch("streamlit.logout") as logout:
            self.app.sidebar.button[0].click()
            self.run_app()
            logout.assert_called_once_with()
        self.assert_locked()
        self.assertNotIn("schedule_rows", self.app.session_state)
