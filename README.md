# Media Production Workflow Toolkit

A free, open-source Streamlit workspace for independent filmmakers, cinematographers, and video production teams. It runs locally or on a host and requires Google sign-in with an approved email address.

## Features

- **Production checklist generator** with templates for narrative, commercial, documentary/interview, and music video productions. Add project-specific tasks, track progress, and export a CSV.
- **Shoot-day scheduler** with editable activities and durations, sequential start/end times, wrap-overrun flags, and overnight wrap support.
- **Camera and gear checklist** grouped by camera, lighting/grip, sound, and production. Add custom kit, track packed items, and export a CSV.
- **Post-production delivery checklist** covering picture, sound, clearance, quality control, archive, and handoff, with progress and CSV export.
- **Video export reference** for YouTube, Shorts, Instagram, TikTok, and client/archive masters.

Checklists are maintained in Streamlit session state and can be downloaded as CSV. They are not saved to a server or automatically persisted after the browser session ends.

## Requirements

- Python 3.10 or newer
- pip

## Install and run

```bash
git clone https://github.com/kumaradeshsoc22-ai/codex-media-workflow-toolkit.git
cd codex-media-workflow-toolkit
python -m venv .venv
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install dependencies and prepare a new local secrets file:

```bash
python -m pip install -r requirements.txt
cp -n .streamlit/secrets.toml.example .streamlit/secrets.toml
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

### Configure sign-in before starting

1. Create a Google OAuth **Web application** client in [Google Cloud](https://console.cloud.google.com/auth/clients). Configure the consent screen and add test users if required. Register exactly `http://localhost:8501/oauth2callback` for local use.
2. In `.streamlit/secrets.toml`, set `client_id` and `client_secret` from Google. Paste the random value generated above into `cookie_secret`. Keep this ignored file private. Never commit credentials.
3. Set `allowed_emails` to a list such as `["producer@example.com"]` using your own verified Google email addresses. Every approved user has the same workspace features. Restart Streamlit after configuration changes.
4. For hosting, put the settings in the host's secrets manager, use a separate cookie secret and register the exact HTTPS callback URL ending in `/oauth2callback` both there and in Google Cloud.

```bash
streamlit run app.py
```

Streamlit prints a local URL, usually `http://localhost:8501`. Stop with `Ctrl+C`.

### How access works

Before displaying any workspace page, the app checks configuration and uses [Streamlit OIDC](https://docs.streamlit.io/develop/concepts/connections/authentication) for sign-in. Google handles passwords. Streamlit manages the callback and identity cookie. Leave token exposure disabled. The app reads identity claims and does not save OAuth tokens or passwords.

Every script run requires a verified, approved email and an unexpired identity. Missing setup keeps the workspace locked. If access expires, sign out and sign in again. Sign-out clears the current session's work, so download any CSVs first. Other open tabs can retain their own active sessions until rechecked or closed. There is no persistent project store.

## Tests

Run the automated unit tests from the project root:

```bash
python -m unittest discover -s tests -v
```

The access tests simulate identities. For a live check, open a private window, verify that navigation is hidden before sign-in, try an unlisted account, then use an approved account and verify CSV download and sign-out.

## Export reference notes

The presets are practical starting points, not guarantees of platform acceptance. Match the frame rate to the source and check current platform requirements and safe areas before export. The YouTube entry follows YouTube's H.264 and source-frame-rate guidance. Vertical presets use common 9:16 delivery dimensions. See the linked official references in the app for current guidance.

## Publish this project to GitHub

1. Create an empty public repository on GitHub named `media-production-workflow-toolkit`.
2. From this project directory, initialize git and make the first commit:

   ```bash
   git init
   git add .
   git commit -m "Build Media Production Workflow Toolkit"
   git branch -M main
   ```

3. Connect the repository and push (replace the placeholder with your repository URL):

   ```bash
   git remote add origin https://github.com/kumaradeshsoc22-ai/codex-media-workflow-toolkit.git
   git push -u origin main
   ```

4. Confirm the README and MIT license appear on the repository page. To publish a hosted demo later, Streamlit Community Cloud can deploy from a GitHub repository using `app.py` as the entry point and `requirements.txt` for dependencies.

## Project structure

```text
app.py                      Streamlit interface
media_workflow/auth.py      Sign-in and access checks
tests/test_auth.py          Workspace access tests
media_workflow/data.py      Checklist templates and export reference
media_workflow/planning.py  Scheduling and checklist helper functions
media_workflow/exports.py   Safe CSV serialization helpers
tests/test_planning.py      Automated unit tests
requirements.txt            Runtime dependency
LICENSE                     MIT license
```

## License

MIT. See [LICENSE](LICENSE).
