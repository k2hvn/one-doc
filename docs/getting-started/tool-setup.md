# Tool Setup

Install and verify each required tool **one by one**. Copy a prompt into your AI assistant or run the check command directly (works on **macOS** and **Windows**).

---

## 1. Git & GitHub CLI (`gh`)

Required by all repositories.

```bash
git --version
gh --version
```

**Prompt:**

```text
Check if `git` and `gh` are installed and print their versions. If missing, give or run the install command for my OS (macOS Homebrew / Windows winget), verify both commands succeed, and check `git config user.name` and `git config user.email`. Do not print any tokens or secrets.
```

---

## 2. Docker & Docker Compose

Required for `docker-compose.yml` and container builds.

```bash
docker --version
docker compose version
docker info
```

**Prompt:**

```text
Check if Docker and Docker Compose v2 (`docker compose version`) are installed and the daemon is running (`docker info`). If missing, guide me to install and start Docker Desktop (or OrbStack on macOS), then verify with `docker run --rm hello-world`.
```

---

## 3. PostgreSQL & Redis

Required by `one-api` (PostgreSQL `14+`; Docker Compose runs `redis:7-alpine`).

```bash
psql --version
redis-cli --version
```

**Prompt:**

```text
Check if PostgreSQL (`psql`, `postgres`) 14+ and `redis-cli` are installed. Note `docker-compose.yml` provides `redis:7-alpine`, so I mainly need PostgreSQL 14+ and `psql`. Install and start PostgreSQL for my OS (macOS / Windows) if missing, then verify `psql` connects.
```

---

## 4. Go, Make & Poppler

Required by `one-api` (`go 1.27.3`, `make`, Poppler for PDF imports), `one-queue` (`go 1.26.0`), and `one-cli` (`go 1.24`).

**macOS (zsh/bash):**

```bash
go version && make --version && which pdftotext pdftohtml pdfimages
```

**Windows (PowerShell):**

```powershell
go version; make --version; where.exe pdftotext pdftohtml pdfimages
```

**Prompt:**

```text
Check `go version`, `make --version`, and Poppler (`pdftotext`, `pdftohtml`, `pdfimages`). Install or upgrade Go to 1.27.x and install `make` and Poppler (`brew install poppler` on macOS / `winget` or `choco` on Windows) if missing, then verify all binaries are on PATH.
```

---

## 5. Node.js & npm

Required by `one-web` (`node >=26 <27` in `one-web/package.json`).

```bash
node -v
npm -v
```

**Prompt:**

```text
Check `node -v` and `npm -v`. `one-web` requires Node.js `>=26 <27`. If missing or out of range, install and switch to Node 26 (e.g., via `nvm` / `fnm` on macOS or `nvm-windows` / `fnm` on Windows), then verify `node -v` and `npm -v`.
```

---

## 6. Python 3.11+

Required by `one-ai/service`, `one-mcp`, and `one-doc`.

**macOS (zsh/bash):**

```bash
python3 --version && python3 -m pip --version
```

**Windows (PowerShell):**

```powershell
python --version; python -m pip --version
```

**Prompt:**

```text
Check Python (`python3` on macOS / `python` or `py -3` on Windows), `pip`, and `venv`. `one-ai/service` and `one-mcp` require Python >=3.11 (3.12 recommended). Install Python 3.12 if missing or older, then verify.
```

---

## 7. Flutter & Dart (Optional)

Required only for `one-mob` (`sdk: '>=3.2.0 <4.0.0'`).

```bash
flutter --version
dart --version
```

**Prompt:**

```text
Check `flutter --version`, `dart --version`, and `flutter doctor`. If missing or incomplete for my OS (macOS / Windows), guide me to install and configure Flutter (Dart >=3.2.0 <4.0.0) until `flutter doctor` passes.
```

---

## 8. Helm & kubectl (Optional)

Required only for `one-charts` template validation.

```bash
helm version
kubectl version --client
```

**Prompt:**

```text
Check if `helm` and `kubectl` are installed (`helm version`, `kubectl version --client`). Install any missing tool for my OS (macOS / Windows) and verify both succeed.
```
