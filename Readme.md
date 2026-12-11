# one-doc

Dedicated Sphinx (`sphinx_rtd_theme` + MyST Markdown) documentation repository for the **`one` platform**.

## Local Preview

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
sphinx-build -b html -W docs _build/html
```

Open `_build/html/index.html` in your browser (or serve it with `python3 -m http.server -d _build/html 8000`).

## Publishing

- **Read the Docs**: Configured via [`.readthedocs.yaml`](.readthedocs.yaml) and [`docs/conf.py`](docs/conf.py). Connect `k2hvn/one-doc` in Read the Docs to build automatically on push.
- **GitHub Pages & CI**: Configured via [`.github/workflows/docs.yml`](.github/workflows/docs.yml). Every push and pull request runs `sphinx-build -b html -W --keep-going docs _build/html`, and pushes to `init` or `main` publish to GitHub Pages.
