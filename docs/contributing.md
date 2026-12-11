# Contributing to `one-doc`

`one-doc` uses **MkDocs** with **Material for MkDocs**, published via **Read the Docs** and **GitHub Pages**.

## Previewing Locally

```bash
cd one-doc
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

Then open `http://127.0.0.1:8000`.

## Validation Before Pushing

Always run the strict build before opening a Pull Request:

```bash
mkdocs build --strict
```

This fails on broken internal links, missing files in `nav`, or invalid Markdown extensions.

## Branch & PR Workflow

1. Sync `init`:
   ```bash
   git checkout init && git pull origin init
   ```
2. Create a `docs/<slug>` branch:
   ```bash
   git checkout -b docs/update-getting-started
   ```
3. Edit files under `docs/` or `mkdocs.yml`, run `mkdocs build --strict`, commit, push, and open a PR targeting `init`.
4. Once merged, GitHub Actions automatically builds and deploys to GitHub Pages, and Read the Docs builds from the updated branch.
