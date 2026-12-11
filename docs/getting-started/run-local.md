# Run Platform Locally

After completing [Tool Setup](tool-setup.md), clone the repositories, configure `.env`, and start the backing data stores and platform services with Docker Compose.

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
| `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD` | Local PostgreSQL container credentials |
| `DB_HOST`, `DB_PORT` | PostgreSQL host (`postgres` in Docker, `localhost` for native) and port (`5432`) |
| `REDIS_PASSWORD` | Password for local `redis` |
| `KEYCLOAK_URL` | OIDC / Keycloak issuer URL |
| `JUDGE0_URL`, `JUDGE0_AUTH_TOKEN`, `JUDGE0_LANGUAGE_IDS` | Code execution sandbox |
| `FILE_ENCRYPTION_KEY` | File encryption key for `one-api` |
| `AI_SERVICE_TOKEN` | Internal service token (default: `dev-ai-service-token`) |
| `WEB_ORIGIN` | Allowed origin (e.g. `http://localhost:8001`) |

**Prompt:**

```text
Without printing any secret values, check if `.env` exists at the workspace root and verify all required keys (`POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `DB_HOST`, `REDIS_PASSWORD`, `KEYCLOAK_URL`, `JUDGE0_URL`, `JUDGE0_AUTH_TOKEN`, `JUDGE0_LANGUAGE_IDS`, `FILE_ENCRYPTION_KEY`) are set and non-empty. List only missing key names.
```

---

## 3. Start Local Dependencies (PostgreSQL & Redis)

Save this starter `docker-compose.deps.yml` in your workspace root so you do **not** need to install PostgreSQL or Redis locally:

```yaml
services:
  postgres:
    image: postgres:17-alpine
    restart: unless-stopped
    ports:
      - "127.0.0.1:${DB_PORT:-5432}:5432"
    environment:
      POSTGRES_DB: ${POSTGRES_DB:-one}
      POSTGRES_USER: ${POSTGRES_USER:-one}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?Set POSTGRES_PASSWORD in .env}
    volumes:
      - postgres-data:/var/lib/postgresql/data
    networks:
      - lms_network
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $${POSTGRES_USER:-one} -d $${POSTGRES_DB:-one}"]
      interval: 5s
      timeout: 3s
      retries: 10

  redis:
    image: redis:7-alpine
    restart: unless-stopped
    command: ["redis-server", "--appendonly", "yes", "--maxmemory", "1gb", "--maxmemory-policy", "noeviction", "--requirepass", "${REDIS_PASSWORD:?Set REDIS_PASSWORD in .env}"]
    ports:
      - "127.0.0.1:6379:6379"
    environment:
      REDIS_PASSWORD: ${REDIS_PASSWORD:?Set REDIS_PASSWORD in .env}
    volumes:
      - redis-data:/data
    networks:
      - lms_network
    healthcheck:
      test: ["CMD-SHELL", "redis-cli -a \"$$REDIS_PASSWORD\" ping | grep -q PONG"]
      interval: 5s
      timeout: 3s
      retries: 10

volumes:
  postgres-data:
  redis-data:

networks:
  lms_network:
```

Start only PostgreSQL & Redis (for native service development):

```bash
docker compose -f docker-compose.deps.yml up -d
```

**Prompt:**

```text
Create `docker-compose.deps.yml` in my workspace root with `postgres:17-alpine` and `redis:7-alpine` (including healthchecks, named volumes, and `lms_network`), check that required `.env` variables exist without printing secrets, start both containers with `docker compose -f docker-compose.deps.yml up -d`, and verify both are healthy.
```

---

## 4. Start Full Stack (Docker Compose)

Combine `docker-compose.deps.yml` with the root `docker-compose.yml` (works on both **macOS** and **Windows**):

```bash
docker compose -f docker-compose.deps.yml -f docker-compose.yml up -d --build
```

*(If using an external PostgreSQL, run `docker compose up -d --build` or `./build.sh --compose-only` on macOS.)*

### Ports & Health Checks

| Service | Port | Endpoint |
| :--- | :--- | :--- |
| `one-web` | `8001` | `http://localhost:8001` |
| `one-api` | `8090` | `http://localhost:8090/health` |
| `one-mcp` | `8096` | `http://localhost:8096/health` |
| `one-queue` | `8097` | `http://localhost:8097/health` |
| `livekit` | `17880` | `http://localhost:17880/` |
| `postgres` | `5432` | `localhost:5432` |
| `redis` | `6379` | `localhost:6379` |
| `one-ai` | `8095` (internal) | `http://localhost:8095/health` |

```bash
docker compose ps
docker compose logs -f api web
```

**Prompt:**

```text
Start the `one` platform locally with `docker compose -f docker-compose.deps.yml -f docker-compose.yml up -d --build`, check `8090/health`, `8096/health`, `8097/health`, and `8001`, and summarize any errors from `docker compose logs` without printing secrets.
```

---

## 5. Run Individual Services Natively

Ensure `postgres` and `redis` are running (`docker compose -f docker-compose.deps.yml up -d`), then run your target service:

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
