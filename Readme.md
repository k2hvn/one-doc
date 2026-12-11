# one-doc

Dedicated Sphinx (`sphinx_rtd_theme` + MyST Markdown) documentation repository for the **`one` platform**.

## Local Preview

**macOS (zsh/bash):**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
sphinx-build -b html -W docs _build/html
python3 -m http.server -d _build/html 8000
```

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
sphinx-build -b html -W docs _build/html
python -m http.server -d _build/html 8000
```

Open `http://127.0.0.1:8000` in your browser.

## Publishing & Branch Previews

- **Read the Docs**: Configured via [`.readthedocs.yaml`](.readthedocs.yaml) and [`docs/conf.py`](docs/conf.py). Enable branch/PR builds in Read the Docs to get the built-in bottom-left version/branch switcher.
- **GitHub Pages & CI**: Configured via [`.github/workflows/docs.yml`](.github/workflows/docs.yml). Pushes to `init`/`main` deploy automatically. To preview any other branch on GitHub Pages:
  1. Ensure **Settings → Environments → `github-pages` → Deployment branches** allows the branch (or **All branches**).
  2. Go to **Actions → Documentation CI & Publish → Run workflow** and select the branch to preview.
