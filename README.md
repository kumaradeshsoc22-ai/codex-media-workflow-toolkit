# Media Production Workflow Toolkit

A free, open-source Streamlit workspace for independent filmmakers, cinematographers, and video production teams. It runs locally and needs no account, paid API, or external service.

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
git clone https://github.com/YOUR-USERNAME/media-production-workflow-toolkit.git
cd media-production-workflow-toolkit
python -m venv .venv
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install dependencies and launch:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Streamlit prints a local URL, usually `http://localhost:8501`. Stop with `Ctrl+C`.

## Tests

Run the automated unit tests from the project root:

```bash
python -m unittest discover -s tests -v
```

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
   git remote add origin https://github.com/YOUR-USERNAME/media-production-workflow-toolkit.git
   git push -u origin main
   ```

4. Confirm the README and MIT license appear on the repository page. To publish a hosted demo later, Streamlit Community Cloud can deploy from a GitHub repository using `app.py` as the entry point and `requirements.txt` for dependencies.

## Project structure

```text
app.py                      Streamlit interface
media_workflow/data.py      Checklist templates and export reference
media_workflow/planning.py  Scheduling and checklist helper functions
media_workflow/exports.py   Safe CSV serialization helpers
tests/test_planning.py      Automated unit tests
requirements.txt            Runtime dependency
LICENSE                     MIT license
```

## License

MIT. See [LICENSE](LICENSE).
