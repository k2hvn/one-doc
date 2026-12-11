# Tool Setup (Step-by-Step Prompts)

Use this page to check and install each required tool **one by one**. Every tool includes:

- **Why it is needed** and the target version used by the `one` repositories.
- **Quick verification command** to run in your terminal.
- **Copy-pasteable Setup Prompt** you can give to your AI assistant (Antigravity, Copilot, Claude, etc.) to inspect your OS, install or upgrade that specific tool safely, and verify it works.

!!! tip "How to use the prompts"
    Work through the tools in order. Copy **one prompt at a time** into your AI assistant, wait until the verification command succeeds, and then move to the next tool.

---

## 1. Git & GitHub CLI (`gh`)

- **Required by**: All repositories (`one-ai`, `one-api`, `one-web`, `one-mob`, `one-mcp`, `one-queue`, `one-cli`, `one-charts`, `one-doc`)
- **Quick check**:
  ```bash
  git --version && gh --version
  ```

=== "Setup Prompt (Tool 1 — Git & GitHub CLI)"

    ```text
    Check if `git` and GitHub CLI (`gh`) are installed on my machine and print their versions.
    If either is missing, give me or run the exact install command for my OS (macOS Homebrew / Linux apt / Windows winget).
    Then verify `git --version` and `gh --version` succeed, and check that `git config user.name` and `git config user.email` are configured (prompting me if they are empty).
    Do not print any tokens or secrets.
    ```

---

## 2. Docker & Docker Compose

- **Required by**: Local full-stack orchestration (`docker-compose.yml`), container builds, and `build.sh` / `build.ps1`
- **Quick check**:
  ```bash
  docker --version && docker compose version && docker info >/dev/null
  ```

=== "Setup Prompt (Tool 2 — Docker & Docker Compose)"

    ```text
    Check if Docker and Docker Compose v2 (`docker compose version`) are installed and whether the Docker daemon is running (`docker info`).
    If Docker is missing on my OS, guide me to install Docker Desktop (or OrbStack on macOS / Docker Engine + Compose plugin on Linux) and start the daemon.
    Once running, verify with `docker --version`, `docker compose version`, and `docker run --rm hello-world`.
    ```

---

## 3. PostgreSQL & Redis (Local Data Stores)

- **Required by**: `one-api` (PostgreSQL `v14+` recommended; Redis `v6+` — Docker Compose provides `redis:7-alpine` automatically, while `DB_HOST` points to your PostgreSQL instance)
- **Quick check**:
  ```bash
  psql --version && redis-cli --version
  ```

=== "Setup Prompt (Tool 3 — PostgreSQL & Redis)"

    ```text
    Check if PostgreSQL client/server (`psql`, `postgres`) v14+ and Redis (`redis-cli`) are available on my machine.
    Note that `docker-compose.yml` already runs `redis:7-alpine`, so I primarily need PostgreSQL 14+ (either installed locally or running in a Docker container) and `psql` CLI for migrations/testing.
    Help me install PostgreSQL 14+ for my OS if missing, start the service, and verify I can connect with `psql`.
    ```

---

## 4. Go, Make & Poppler

- **Required by**:
  - `one-api` (`go 1.27.0` / toolchain `go1.27.3`, `make`, plus **Poppler** `pdftotext`, `pdftohtml`, `pdfimages` for PDF imports)
  - `one-queue` (`go 1.26.0`)
  - `one-cli` (`go 1.24`)
- **Quick check**:
  ```bash
  go version && make --version && which pdftotext pdftohtml pdfimages
  ```

=== "Setup Prompt (Tool 4 — Go, Make & Poppler)"

    ```text
    Check my installed Go version (`go version`), `make --version`, and Poppler binaries (`pdftotext`, `pdftohtml`, `pdfimages`).
    `one-api/go.mod` targets Go 1.27.0 (toolchain go1.27.3), `one-queue` targets Go 1.26.0, and `one-cli` targets Go 1.24.
    If Go is missing or older than 1.27, install or upgrade Go to 1.27.x for my OS.
    If `make` or Poppler (`poppler` via Homebrew on macOS / `poppler-utils` on Linux) is missing, install them and ensure all binaries are on my PATH.
    Verify all checks pass at the end.
    ```

---

## 5. Node.js & npm

- **Required by**: `one-web` (`engines.node: ">=26 <27"` in `one-web/package.json`)
- **Quick check**:
  ```bash
  node -v && npm -v
  ```

=== "Setup Prompt (Tool 5 — Node.js & npm)"

    ```text
    Check my Node.js and npm versions (`node -v`, `npm -v`).
    `one-web/package.json` requires Node.js `>=26 <27`.
    If Node.js is missing or outside `>=26 <27`, help me install Node 26 (preferably via `nvm`, `fnm`, or my OS package manager) and switch to it.
    Then verify `node -v` is v26.x and `npm -v` works.
    ```

---

## 6. Python 3.11+

- **Required by**:
  - `one-ai/service` and `one-ai/service/interview_agent` (`requires-python >=3.11`)
  - `one-mcp` (`requires-python >=3.11`)
  - `one-doc` (`mkdocs-material` local preview)
- **Quick check**:
  ```bash
  python3 --version && python3 -m pip --version
  ```

=== "Setup Prompt (Tool 6 — Python 3.11+)"

    ```text
    Check `python3 --version`, `python3 -m pip --version`, and whether `python3 -m venv` works on my machine.
    `one-ai/service` and `one-mcp` require Python >=3.11 (Python 3.12 is recommended and matches Read the Docs).
    If Python is missing or below 3.11, install Python 3.12 for my OS and verify `python3 --version` and `pip` work.
    ```

---

## 7. Flutter & Dart (Optional — Mobile App)

- **Required by**: `one-mob` (`sdk: '>=3.2.0 <4.0.0'` in `one-mob/pubspec.yaml`)
- **Skip if**: You are not building or testing the mobile app locally.
- **Quick check**:
  ```bash
  flutter --version && dart --version
  ```

=== "Setup Prompt (Tool 7 — Flutter & Dart)"

    ```text
    Check if Flutter and Dart are installed (`flutter --version`, `dart --version`) and run `flutter doctor`.
    `one-mob/pubspec.yaml` requires Dart SDK `>=3.2.0 <4.0.0`.
    If Flutter is missing or needs toolchain setup (Xcode on macOS / Android SDK / Chrome for web), guide me step-by-step to install and configure it until `flutter doctor` has no blocking errors for my target platform.
    ```

---

## 8. Helm & kubectl (Optional — Kubernetes Charts)

- **Required by**: `one-charts` chart linting and template validation
- **Skip if**: You are only running services locally and not working on Kubernetes charts.
- **Quick check**:
  ```bash
  helm version && kubectl version --client
  ```

=== "Setup Prompt (Tool 8 — Helm & kubectl)"

    ```text
    Check if `helm` and `kubectl` are installed (`helm version`, `kubectl version --client`).
    If either is missing, install them for my OS and verify both commands succeed.
    ```

---

## Next Step

Once your required tools are verified, continue to **[Run Platform Locally](run-local.md)** to clone the repositories, configure `.env`, and start the local stack.
