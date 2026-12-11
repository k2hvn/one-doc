# Contributing to `one-doc`

`one-doc` uses **Sphinx** with **`sphinx_rtd_theme`** and **MyST Markdown**, published via **Read the Docs** and **GitHub Pages**.

## Building & Previewing Locally

```bash
cd one-doc
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
sphinx-build -b html -W --keep-going docs _build/html
python3 -m http.server -d _build/html 8000
```

Then open `http://127.0.0.1:8000`.

## Validation Before Pushing

Always run Sphinx with `-W` (warnings as errors) before opening a Pull Request:

```bash
sphinx-build -b html -W --keep-going docs _build/html
```

## Branch & PR Workflow

1. Sync `init`:
   ```bash
   git checkout init && git pull origin init
   ```
2. Create a `docs/<slug>` branch:
   ```bash
   git checkout -b docs/update-getting-started
   ```
3. Edit files under `docs/`, run `sphinx-build -b html -W --keep-going docs _build/html`, commit, push, and open a PR targeting `init`.
4. Once merged, GitHub Actions automatically builds and deploys to GitHub Pages, and Read the Docs builds from the updated branch.
