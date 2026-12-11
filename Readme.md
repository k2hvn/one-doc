# one-doc

Dedicated Read the Docs & MkDocs documentation repository for the **`one` platform**.

## Local Preview

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

Open `http://127.0.0.1:8000` in your browser. Changes in `docs/` reload live.

To run the strict validation build used in CI:

```bash
mkdocs build --strict
```

## Publishing

- **Read the Docs**: Configured via [`.readthedocs.yaml`](.readthedocs.yaml) and [`mkdocs.yml`](mkdocs.yml). Connect `k2hvn/one-doc` in Read the Docs to build automatically on push.
- **GitHub Pages & CI**: Configured via [`.github/workflows/docs.yml`](.github/workflows/docs.yml). Every push and pull request runs `mkdocs build --strict`, and pushes to `init` or `main` publish to GitHub Pages (enable **Settings → Pages → Source: GitHub Actions**).
