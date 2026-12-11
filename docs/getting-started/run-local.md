# Run Platform Locally

After completing [Tool Setup](tool-setup.md), clone the repositories, configure `.env`, and start the local stack.

---

## 1. Clone Repositories

**macOS (zsh/bash):**

```bash
mkdir -p ~/one && cd ~/one

git clone https://github.com/k2hvn/one-ai.git
git clone https://github.com/k2hvn/one-api.git
git clone https://github.com/k2hvn/one-web.git
git clone https://github.com/k2hvn/one-mcp.git
git clone https://github.com/k2hvn/one-queue.git
git clone https://github.com/k2hvn/one-cli.git
git clone https://github.com/k2hvn/one-mob.git
git clone https://github.com/k2hvn/one-doc.git
```

**Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\one" | Out-Null
Set-Location "$HOME\one"

git clone https://github.com/k2hvn/one-ai.git
git clone https://github.com/k2hvn/one-api.git
git clone https://github.com/k2hvn/one-web.git
git clone https://github.com/k2hvn/one-mcp.git
git clone https://github.com/k2hvn/one-queue.git
git clone https://github.com/k2hvn/one-cli.git
git clone https://github.com/k2hvn/one-mob.git
git clone https://github.com/k2hvn/one-doc.git
```

**Prompt:**

```text
In my workspace root, check which `one-*` repos (`one-ai`, `one-api`, `one-web`, `one-mcp`, `one-queue`, `one-cli`, `one-mob`, `one-doc`) exist, clone any missing ones from `https://github.com/k2hvn/<repo>.git`, and confirm each is on its default branch (`init` for `one-ai` and `one-doc`, `master` for the rest).
```

---

## 2. Configure `.env`

Create `.env` in the workspace root (never commit or print secrets):

| Variable | Purpose |
| :--- | :--- |
| `REDIS_PASSWORD` | Password for local `redis` |
| `DB_HOST`, `DB_PORT` | PostgreSQL host and port (`5432`) |
| `KEYCLOAK_URL` | OIDC / Keycloak issuer URL |
| `JUDGE0_URL`, `JUDGE0_AUTH_TOKEN`, `JUDGE0_LANGUAGE_IDS` | Code execution sandbox |
| `FILE_ENCRYPTION_KEY` | File encryption key for `one-api` |
| `AI_SERVICE_TOKEN` | Internal service token (default: `dev-ai-service-token`) |
| `WEB_ORIGIN` | Allowed origin (e.g. `http://localhost:8001`) |

**Prompt:**

```text
Without printing any secret values, check if `.env` exists at the workspace root and verify all required keys (`REDIS_PASSWORD`, `DB_HOST`, `KEYCLOAK_URL`, `JUDGE0_URL`, `JUDGE0_AUTH_TOKEN`, `JUDGE0_LANGUAGE_IDS`, `FILE_ENCRYPTION_KEY`) are set and non-empty. List only missing key names.
```

---

## 3. Start Full Stack (Docker Compose)

Works on both **macOS** and **Windows**:

```bash
docker compose up -d --build
```

*(macOS/Linux shortcut: `./build.sh --compose-only`)*

### Ports & Health Checks

| Service | Port | Endpoint |
| :--- | :--- | :--- |
| `one-web` | `8001` | `http://localhost:8001` |
| `one-api` | `8090` | `http://localhost:8090/health` |
| `one-mcp` | `8096` | `http://localhost:8096/health` |
| `one-queue` | `8097` | `http://localhost:8097/health` |
| `livekit` | `17880` | `http://localhost:17880/` |
| `one-ai` | `8095` (internal) | `http://localhost:8095/health` |

```bash
docker compose ps
docker compose logs -f api web
```

**Prompt:**

```text
Start the `one` platform locally with `docker compose up -d --build`, check `8090/health`, `8096/health`, `8097/health`, and `8001`, and summarize any errors from `docker compose logs` without printing secrets.
```

---

## 4. Run Individual Services Natively

### `one-web`

```bash
cd one-web
npm ci
npm run dev
```

### `one-api`

```bash
cd one-api
go build ./...
go test ./...
```

*(macOS/Linux with `make`: `make build`)*

### `one-queue` & `one-cli`

**macOS (zsh/bash):**

```bash
cd one-queue && go vet ./... && go test ./...
cd ../one-cli && go vet ./... && go test ./... && go build .
```

**Windows (PowerShell):**

```powershell
cd one-queue; go vet ./...; go test ./...
cd ..\one-cli; go vet ./...; go test ./...; go build .
```

### `one-mcp` & `one-ai`

**macOS (zsh/bash):**

```bash
cd one-mcp && python3 -m unittest discover -s tests -v
cd ../one-ai && python3 -m compileall -q service/src service/interview_agent && python3 -m unittest discover -s service/tests -v
```

**Windows (PowerShell):**

```powershell
cd one-mcp; python -m unittest discover -s tests -v
cd ..\one-ai; python -m compileall -q service/src service/interview_agent; python -m unittest discover -s service/tests -v
```

### `one-mob`

```bash
cd one-mob
flutter pub get
flutter analyze
flutter test
```
