# Run Platform Locally

After completing [Tool Setup](tool-setup.md), clone the repositories, configure `.env`, and start the full stack with Docker Compose.

---

## 1. Clone Repositories

**macOS (zsh/bash):**

```bash
mkdir -p ~/one && cd ~/one

git clone -b init https://github.com/k2hvn/one-ai.git
git clone -b init https://github.com/k2hvn/one-api.git
git clone -b init https://github.com/k2hvn/one-web.git
git clone -b init https://github.com/k2hvn/one-mcp.git
git clone -b init https://github.com/k2hvn/one-queue.git
git clone -b init https://github.com/k2hvn/one-cli.git
git clone -b init https://github.com/k2hvn/one-mob.git
git clone -b init https://github.com/k2hvn/one-test.git
git clone -b init https://github.com/k2hvn/one-doc.git
```

**Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\one" | Out-Null
Set-Location "$HOME\one"

git clone -b init https://github.com/k2hvn/one-ai.git
git clone -b init https://github.com/k2hvn/one-api.git
git clone -b init https://github.com/k2hvn/one-web.git
git clone -b init https://github.com/k2hvn/one-mcp.git
git clone -b init https://github.com/k2hvn/one-queue.git
git clone -b init https://github.com/k2hvn/one-cli.git
git clone -b init https://github.com/k2hvn/one-mob.git
git clone -b init https://github.com/k2hvn/one-test.git
git clone -b init https://github.com/k2hvn/one-doc.git
```

**Prompt:**

```text
In my workspace root, check which `one-*` repos (`one-ai`, `one-api`, `one-web`, `one-mcp`, `one-queue`, `one-cli`, `one-mob`, `one-test`, `one-doc`) exist, clone any missing ones from `https://github.com/k2hvn/<repo>.git` on the `init` branch, and fetch/checkout `init` in each repository.
```

---

## 2. Configure `.env`

Create `.env` in the workspace root from this standalone `.env` template (no external DB, Judge0, LiveKit, or Keycloak required; never commit `.env` or real secrets):

```ini
# Standalone local Docker Compose configuration (no external DB, Judge0, LiveKit, or Keycloak required).
# Copy to .env and adjust secrets/passwords as needed:
#   docker compose up -d

# Network & ports
HOST_BIND_IP=127.0.0.1
WEB_PORT=8001
API_PORT=8090
MCP_PORT=8096
QUEUE_PORT=8097
WEB_ORIGIN=http://localhost:8001

# Application settings
APP_NAME=One API
APP_HOST=0.0.0.0
APP_PORT=8080
APP_ENV=development
LOG_LEVEL=info
GIN_MODE=release
HEALTHCHECK_ENABLED=false

# Bundled PostgreSQL (runs inside docker-compose as service "postgres")
DB_NAME=one-dev
QUEUE_DB_NAME=one-dev-queue
DB_USER=postgres
DB_PASSWORD=change-me-postgres-password
QUEUE_WORKER_REPLICAS=2

# Bundled Redis (runs inside docker-compose as service "redis")
REDIS_PASSWORD=change-me-redis-password

# Auth (local standalone, no Keycloak required)
AUTH_PROVIDER=local
LOCAL_AUTH_ENABLED=true
LOCAL_AUTH_BOOTSTRAP_ADMIN_EMAIL=admin@localhost
LOCAL_AUTH_BOOTSTRAP_ADMIN_PASSWORD=ChangeMe123!

# JWT & File encryption (generate a 32-byte base64 key: openssl rand -base64 32)
JWT_SECRET=change-me-jwt-secret
FILE_ENCRYPTION_KEY=change-me-32-byte-base64-key
FILE_MAX_UPLOAD_MB=500
FILE_LOCAL_PATH=/data/files

# Internal service token
AI_SERVICE_TOKEN=dev-ai-service-token

# Optional integrations (leave empty to keep disabled in standalone mode)
JUDGE0_URL=
JUDGE0_AUTH_TOKEN=
JUDGE0_LANGUAGE_IDS=
LIVEKIT_URL=
LIVEKIT_API_KEY=
LIVEKIT_API_SECRET=
```

**Prompt:**

```text
Without printing any secret values, check if `.env` exists at the workspace root and verify all required keys (`DB_NAME`, `QUEUE_DB_NAME`, `DB_USER`, `DB_PASSWORD`, `REDIS_PASSWORD`, `AUTH_PROVIDER`, `LOCAL_AUTH_BOOTSTRAP_ADMIN_EMAIL`, `LOCAL_AUTH_BOOTSTRAP_ADMIN_PASSWORD`, `JWT_SECRET`, `FILE_ENCRYPTION_KEY`, `AI_SERVICE_TOKEN`) are set and non-empty. List only missing key names.
```

---

## 3. Complete Local `docker-compose.yml`

First, create `docker/postgres/init-databases.sh` in the workspace root so PostgreSQL automatically initializes the queue database (`QUEUE_DB_NAME`) on first startup:

```sh
#!/bin/sh
set -eu

if [ -n "${QUEUE_DB_NAME:-}" ] && [ "${QUEUE_DB_NAME}" != "${POSTGRES_DB:-}" ]; then
  psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" \
    -v queue_db="$QUEUE_DB_NAME" <<'EOSQL'
SELECT format('CREATE DATABASE %I', :'queue_db')
WHERE NOT EXISTS (SELECT 1 FROM pg_database WHERE datname = :'queue_db')\gexec
EOSQL
fi
```

Then save this complete `docker-compose.yml` in your workspace root to run the core stack (`postgres`, `redis`, `api`, `mcp`, `ai`, `ai-worker`, `web`, `queue`, `queue-worker`) locally, with optional profiles for `livekit` (`livekit`, `interview-agent`), `playwright`, and `keycloak`:

```yaml
services:
  postgres:
    image: postgres:16-alpine
    restart: unless-stopped
    stop_grace_period: 60s
    environment:
      POSTGRES_USER: ${DB_USER:-postgres}
      POSTGRES_PASSWORD: ${DB_PASSWORD:-postgres}
      POSTGRES_DB: ${DB_NAME:-one}
      QUEUE_DB_NAME: ${QUEUE_DB_NAME:-one_queue}
    volumes:
      - postgres-data:/var/lib/postgresql/data
      - ./docker/postgres/init-databases.sh:/docker-entrypoint-initdb.d/01-create-queue-db.sh:ro
    networks:
      - lms_network
    deploy:
      resources:
        limits:
          cpus: "2.0"
          memory: 2G
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U \"$$POSTGRES_USER\" -d \"$$POSTGRES_DB\""]
      interval: 5s
      timeout: 5s
      retries: 15

  redis:
    image: redis:7-alpine
    restart: unless-stopped
    stop_grace_period: 60s
    # noeviction prevents silent eviction of live sessions, locks, and Redis Streams queue keys.
    command: ["redis-server", "--appendonly", "yes", "--maxmemory", "1gb", "--maxmemory-policy", "noeviction", "--requirepass", "${REDIS_PASSWORD:-dev-redis-password}"]
    environment:
      REDIS_PASSWORD: ${REDIS_PASSWORD:-dev-redis-password}
    volumes:
      - redis-data:/data
    networks:
      - lms_network
    deploy:
      resources:
        limits:
          cpus: "1.0"
          memory: 1280M
    healthcheck:
      test: ["CMD-SHELL", "redis-cli -a \"$$REDIS_PASSWORD\" ping | grep -q PONG"]
      interval: 5s
      timeout: 3s
      retries: 10

  api:
    # image: cr.k2h.vn/one-api:latest
    build:
      context: ./one-api
      dockerfile: Dockerfile
    restart: unless-stopped
    stop_grace_period: 160s
    ports:
      - "${HOST_BIND_IP:-127.0.0.1}:${API_PORT:-8090}:8080"
    volumes:
      # Uploaded files for the default local storage
      - file-data:/data/files
    env_file:
      - .env
    environment:
      APP_PORT: 8080
      INTERVIEW_RECORDING_TEMP_DIR: /data/files/interview-recording-staging
      REDIS_HOST: redis
      REDIS_PORT: 6379
      REDIS_PASSWORD: ${REDIS_PASSWORD:-dev-redis-password}
      # Defaults to the bundled postgres service; set COMPOSE_DB_HOST / COMPOSE_DB_PORT
      # / COMPOSE_DB_SSLMODE only if targeting an external PostgreSQL instance.
      DB_HOST: ${COMPOSE_DB_HOST:-postgres}
      DB_PORT: ${COMPOSE_DB_PORT:-5432}
      DB_NAME: ${DB_NAME:-one}
      DB_USER: ${DB_USER:-postgres}
      DB_PASSWORD: ${DB_PASSWORD:-postgres}
      DB_SSLMODE: ${COMPOSE_DB_SSLMODE:-disable}
      DB_MAX_CONNS: "${DB_MAX_CONNS:-20}"
      AUTH_PROVIDER: ${AUTH_PROVIDER:-local}
      LOCAL_AUTH_ENABLED: ${LOCAL_AUTH_ENABLED:-true}
      KEYCLOAK_URL: ${KEYCLOAK_URL:-}
      KEYCLOAK_REALM: ${KEYCLOAK_REALM:-one}
      KEYCLOAK_CLIENT_ID: ${KEYCLOAK_CLIENT_ID:-one-web}
      LOCAL_AUTH_ISSUER: ${LOCAL_AUTH_ISSUER:-http://localhost:${API_PORT:-8090}/api/v1/auth}
      LOCAL_AUTH_CLIENT_ID: ${LOCAL_AUTH_CLIENT_ID:-one-web}
      LOCAL_AUTH_JWT_PRIVATE_KEY: ${LOCAL_AUTH_JWT_PRIVATE_KEY:-}
      LOCAL_AUTH_JWT_PRIVATE_KEY_PATH: ${LOCAL_AUTH_JWT_PRIVATE_KEY_PATH:-/data/files/.local-auth-key.pem}
      LOCAL_AUTH_ACCESS_TTL: ${LOCAL_AUTH_ACCESS_TTL:-15m}
      LOCAL_AUTH_REFRESH_TTL: ${LOCAL_AUTH_REFRESH_TTL:-168h}
      LOCAL_AUTH_REGISTRATION_ENABLED: ${LOCAL_AUTH_REGISTRATION_ENABLED:-true}
      LOCAL_AUTH_BOOTSTRAP_ADMIN_EMAIL: ${LOCAL_AUTH_BOOTSTRAP_ADMIN_EMAIL:-}
      LOCAL_AUTH_BOOTSTRAP_ADMIN_USERNAME: ${LOCAL_AUTH_BOOTSTRAP_ADMIN_USERNAME:-}
      LOCAL_AUTH_BOOTSTRAP_ADMIN_PASSWORD: ${LOCAL_AUTH_BOOTSTRAP_ADMIN_PASSWORD:-}
      OIDC_PROVIDERS_JSON: ${OIDC_PROVIDERS_JSON:-}
      ALLOWED_SSO_REDIRECT_ORIGINS: ${ALLOWED_SSO_REDIRECT_ORIGINS:-}
      JUDGE0_URL: ${JUDGE0_URL:-}
      JUDGE0_AUTH_TOKEN: ${JUDGE0_AUTH_TOKEN:-}
      JUDGE0_AUTH_HEADER: ${JUDGE0_AUTH_HEADER:-X-Auth-Token}
      JUDGE0_LANGUAGE_IDS: ${JUDGE0_LANGUAGE_IDS:-}
      JUDGE0_POLL_INTERVAL: ${JUDGE0_POLL_INTERVAL:-10s}
      NOTIFICATION_WEB_URL: ${WEB_ORIGIN:-http://localhost:${WEB_PORT:-8001}}
      FILE_ENCRYPTION_KEY: ${FILE_ENCRYPTION_KEY:-}
      PAYPAL_MODE: ${PAYPAL_MODE:-sandbox}
      PAYPAL_CLIENT_ID: ${PAYPAL_CLIENT_ID:-}
      PAYPAL_CLIENT_SECRET: ${PAYPAL_CLIENT_SECRET:-}
      PAYPAL_RETURN_URL: ${PAYPAL_RETURN_URL:-}
      PAYPAL_CANCEL_URL: ${PAYPAL_CANCEL_URL:-}
      PAYPAL_ALLOW_MOCK: ${PAYPAL_ALLOW_MOCK:-}
      AI_SERVICE_URL: http://ai:8095
      AI_SERVICE_TOKEN: ${AI_SERVICE_TOKEN:-dev-ai-service-token}
      QUEUE_SERVICE_URL: http://queue:8097
      LIVEKIT_URL: ${LIVEKIT_URL:-}
      LIVEKIT_INTERNAL_URL: ${LIVEKIT_INTERNAL_URL:-}
      LIVEKIT_API_KEY: ${LIVEKIT_API_KEY:-}
      LIVEKIT_API_SECRET: ${LIVEKIT_API_SECRET:-}
      LIVEKIT_AGENT_NAME: ${LIVEKIT_AGENT_NAME:-ai-interviewer}
      INTERVIEW_AGENT_SECRET: ${INTERVIEW_AGENT_SECRET:-${AI_SERVICE_TOKEN:-dev-ai-service-token}}
    networks:
      - lms_network
      - edge_network
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy
    deploy:
      resources:
        limits:
          cpus: "1.0"
          memory: 1G
    healthcheck:
      test: ["CMD", "wget", "-qO-", "http://localhost:8080/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 60s

  mcp:
    build:
      context: ./one-mcp
      dockerfile: Dockerfile
    restart: unless-stopped
    stop_grace_period: 30s
    ports:
      - "${HOST_BIND_IP:-127.0.0.1}:${MCP_PORT:-8096}:8096"
    environment:
      MCP_TRANSPORT: http
      MCP_PORT: 8096
      ONE_API_URL: http://api:8080/api/v1
      ONE_API_TOKEN: ${ONE_API_TOKEN:-}
      AI_SERVICE_TOKEN: ${AI_SERVICE_TOKEN:-dev-ai-service-token}
      ONE_WORKSPACE_ROOT: /workspace
    volumes:
      - ./.agents:/workspace/.agents:ro
    networks:
      - lms_network
      - edge_network
    depends_on:
      api:
        condition: service_healthy
    deploy:
      resources:
        limits:
          cpus: "0.5"
          memory: 256M
    healthcheck:
      test: ["CMD", "wget", "-qO-", "http://127.0.0.1:8096/health"]
      interval: 30s
      timeout: 5s
      retries: 3

  ai: &ai-service
    build:
      context: ./one-ai/service
      dockerfile: Dockerfile
    restart: unless-stopped
    stop_grace_period: 60s
    environment: &ai-environment
      PORT: 8095
      AI_ROLE: api
      AI_UVICORN_WORKERS: ${AI_UVICORN_WORKERS:-2}
      ONE_API_URL: http://api:8080/api/v1
      ONE_WEB_URL: ${WEB_ORIGIN:-http://localhost:${WEB_PORT:-8001}}
      MCP_SERVER_URL: http://mcp:8096/mcp
      AI_SERVICE_TOKEN: ${AI_SERVICE_TOKEN:-dev-ai-service-token}
      WORKSPACE_ROOT: /workspace
      QUEUE_POLL_ENABLED: ${QUEUE_POLL_ENABLED:-false}
      QUEUE_POLL_INTERVAL_MS: ${QUEUE_POLL_INTERVAL_MS:-15000}
      EMAIL_POLL_ENABLED: ${EMAIL_POLL_ENABLED:-false}
      AI_MAX_CONCURRENT_RUNS: "${AI_MAX_CONCURRENT_RUNS:-8}"
      AI_RETRY_BACKOFF_MS: ${AI_RETRY_BACKOFF_MS:-180000}
    volumes:
      - ./.aicli/antigravity/cli-home:/etc/one-ai-cli-auth/antigravity-cli:ro
      - ./.aicli/antigravity/gemini-config:/etc/one-ai-cli-auth/gemini-config:ro
      - ./.aicli/antigravity/config-antigravity:/etc/one-ai-cli-auth/config-antigravity:ro
      - ./.aicli/copilot:/etc/one-ai-cli-auth/copilot:ro
    networks:
      - lms_network
      - edge_network
    depends_on:
      api:
        condition: service_healthy
      mcp:
        condition: service_healthy
    deploy:
      resources:
        limits:
          cpus: "2.0"
          memory: 2G
    healthcheck:
      test: ["CMD", "curl", "-fsS", "http://localhost:8095/health"]
      interval: 30s
      timeout: 5s
      retries: 3

  # Exactly one poller instance: email deduplication state is process-local.
  ai-worker:
    <<: *ai-service
    stop_grace_period: 660s
    environment:
      <<: *ai-environment
      AI_ROLE: worker
      BUILTIN_WORKER_NODE_ENABLED: ${BUILTIN_WORKER_NODE_ENABLED:-true}
      AI_WORKER_NODE_NAME: ${AI_WORKER_NODE_NAME:-docker-compose-worker}
      AI_WORKER_NODE_MACHINE_ID: ${AI_WORKER_NODE_MACHINE_ID:-builtin-docker-compose}
      AI_WORKER_NODE_DESCRIPTION: ${AI_WORKER_NODE_DESCRIPTION:-Built-in Docker Compose AI worker node}
      AI_WORKER_NODE_TAGS: ${AI_WORKER_NODE_TAGS:-builtin,docker-compose}
      PW_TEST_CONNECT_WS_ENDPOINT: ${PW_TEST_CONNECT_WS_ENDPOINT:-}
    healthcheck:
      disable: true

  web:
    # image: cr.k2h.vn/one-web:latest
    build:
      context: ./one-web
      dockerfile: Dockerfile
    restart: unless-stopped
    stop_grace_period: 30s
    environment:
      API_URL: http://api:8080/api/v1
      # Browser-facing runtime config served by /api/runtime-config/ (no image
      # rebuild needed). Derived from existing .env values; optional
      # NEXT_PUBLIC_* entries in .env override the defaults.
      PUBLIC_API_URL: ${NEXT_PUBLIC_API_URL:-http://localhost:${API_PORT:-8090}/api/v1}
      PUBLIC_AUTH_PROVIDER: ${NEXT_PUBLIC_AUTH_PROVIDER:-${AUTH_PROVIDER:-local}}
      PUBLIC_KEYCLOAK_URL: ${NEXT_PUBLIC_KEYCLOAK_URL:-${KEYCLOAK_URL:-}}
      PUBLIC_KEYCLOAK_CLIENT_ID: ${NEXT_PUBLIC_KEYCLOAK_CLIENT_ID:-${KEYCLOAK_CLIENT_ID:-one-web}}
      PUBLIC_KEYCLOAK_REALM: ${NEXT_PUBLIC_KEYCLOAK_REALM:-${KEYCLOAK_REALM:-one}}
    ports:
      - "${HOST_BIND_IP:-127.0.0.1}:${WEB_PORT:-8001}:3000"
    networks:
      - edge_network
    depends_on:
      api:
        condition: service_healthy
    deploy:
      resources:
        limits:
          cpus: "1.0"
          memory: 1G
    healthcheck:
      test: ["CMD", "wget", "-qO-", "http://127.0.0.1:3000/api/runtime-config/"]
      interval: 30s
      timeout: 5s
      retries: 3
      start_period: 15s

  # Optional LiveKit & AI Interview Agent stack. Enable with:
  # docker compose --profile livekit up -d
  livekit:
    image: livekit/livekit-server:latest
    profiles: ["livekit"]
    restart: unless-stopped
    stop_grace_period: 60s
    command: --dev --bind 0.0.0.0 --node-ip ${LIVEKIT_NODE_IP:-127.0.0.1} --port ${LIVEKIT_PORT:-17880} --rtc.tcp_port ${LIVEKIT_RTC_TCP_PORT:-17881} --udp-port ${LIVEKIT_UDP_PORT:-17882}
    ports:
      - "${LIVEKIT_PORT:-17880}:${LIVEKIT_PORT:-17880}"
      - "${LIVEKIT_RTC_TCP_PORT:-17881}:${LIVEKIT_RTC_TCP_PORT:-17881}"
      - "${LIVEKIT_UDP_PORT:-17882}:${LIVEKIT_UDP_PORT:-17882}/udp"
    networks:
      - lms_network
      - edge_network
    deploy:
      resources:
        limits:
          cpus: "1.0"
          memory: 1G
    healthcheck:
      test: ["CMD-SHELL", "wget -qO- http://127.0.0.1:${LIVEKIT_PORT:-17880}/ >/dev/null 2>&1 || exit 1"]
      interval: 30s
      timeout: 5s
      retries: 3

  interview-agent:
    build:
      context: ./one-ai/service/interview_agent
      dockerfile: Dockerfile
    profiles: ["livekit"]
    restart: unless-stopped
    stop_grace_period: 60s
    environment:
      ONE_API_URL: http://api:8080/api/v1
      INTERVIEW_AGENT_SECRET: ${INTERVIEW_AGENT_SECRET:-${AI_SERVICE_TOKEN:-dev-ai-service-token}}
      LIVEKIT_URL: ${LIVEKIT_URL:-ws://livekit:${LIVEKIT_PORT:-17880}}
      LIVEKIT_DOCKER_HOST: livekit
      LIVEKIT_PUBLIC_URL: ${LIVEKIT_PUBLIC_URL:-}
      LIVEKIT_API_KEY: ${LIVEKIT_API_KEY:-devkey}
      LIVEKIT_API_SECRET: ${LIVEKIT_API_SECRET:-secret}
      LIVEKIT_AGENT_NAME: ${LIVEKIT_AGENT_NAME:-ai-interviewer}
      STT_PROVIDER: ${STT_PROVIDER:-whisper}
    networks:
      - lms_network
      - edge_network
    depends_on:
      api:
        condition: service_healthy
      livekit:
        condition: service_healthy
    deploy:
      resources:
        limits:
          cpus: "2.0"
          memory: 4G
    healthcheck:
      test: ["CMD", "curl", "-fsS", "http://localhost:8081/"]
      interval: 30s
      timeout: 5s
      retries: 3
      start_period: 30s

  queue:
    build:
      context: ./one-queue
      dockerfile: Dockerfile
    restart: unless-stopped
    stop_grace_period: 30s
    ports:
      - "${HOST_BIND_IP:-127.0.0.1}:${QUEUE_PORT:-8097}:8097"
    env_file:
      - .env
    environment:
      PORT: 8097
      QUEUE_ROLE: ${QUEUE_ROLE:-api}
      QUEUE_DB_MAX_CONNS: ${QUEUE_API_DB_MAX_CONNS:-15}
      QUEUE_DATABASE_URL: ${QUEUE_DATABASE_URL:-}
      DB_HOST: ${COMPOSE_DB_HOST:-postgres}
      DB_PORT: ${COMPOSE_DB_PORT:-5432}
      DB_USER: ${DB_USER:-postgres}
      DB_PASSWORD: ${DB_PASSWORD:-postgres}
      DB_SSLMODE: ${COMPOSE_DB_SSLMODE:-disable}
      QUEUE_DB_NAME: ${QUEUE_DB_NAME:-one_queue}
      REDIS_HOST: redis
      REDIS_PORT: 6379
      REDIS_PASSWORD: ${REDIS_PASSWORD:-dev-redis-password}
      ONE_API_URL: http://api:8080/api/v1
      AI_SERVICE_TOKEN: ${AI_SERVICE_TOKEN:-dev-ai-service-token}
    networks:
      - lms_network
      - edge_network
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy
    deploy:
      resources:
        limits:
          cpus: "0.5"
          memory: 256M
    healthcheck:
      test: ["CMD", "wget", "-qO-", "http://localhost:8097/health"]
      interval: 30s
      timeout: 5s
      retries: 3

  queue-worker:
    build:
      context: ./one-queue
      dockerfile: Dockerfile
    restart: unless-stopped
    stop_grace_period: 690s
    deploy:
      replicas: ${QUEUE_WORKER_REPLICAS:-2}
      resources:
        limits:
          cpus: "0.5"
          memory: 256M
    env_file:
      - .env
    environment:
      PORT: 8097
      QUEUE_ROLE: worker
      QUEUE_DB_MAX_CONNS: ${QUEUE_WORKER_DB_MAX_CONNS:-8}
      QUEUE_DATABASE_URL: ${QUEUE_DATABASE_URL:-}
      DB_HOST: ${COMPOSE_DB_HOST:-postgres}
      DB_PORT: ${COMPOSE_DB_PORT:-5432}
      DB_USER: ${DB_USER:-postgres}
      DB_PASSWORD: ${DB_PASSWORD:-postgres}
      DB_SSLMODE: ${COMPOSE_DB_SSLMODE:-disable}
      QUEUE_DB_NAME: ${QUEUE_DB_NAME:-one_queue}
      REDIS_HOST: redis
      REDIS_PORT: 6379
      REDIS_PASSWORD: ${REDIS_PASSWORD:-dev-redis-password}
      ONE_API_URL: http://api:8080/api/v1
      AI_SERVICE_TOKEN: ${AI_SERVICE_TOKEN:-dev-ai-service-token}
    networks:
      - lms_network
      - edge_network
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy
      queue:
        condition: service_healthy
    healthcheck:
      test: ["CMD", "wget", "-qO-", "http://localhost:8097/health"]
      interval: 30s
      timeout: 5s
      retries: 3

  # Optional Playwright browser server for automated UI tests. Enable with:
  # PW_TEST_CONNECT_WS_ENDPOINT=ws://playwright:3000/ docker compose --profile playwright up -d
  playwright:
    image: mcr.microsoft.com/playwright:v1.52.0-noble
    profiles: ["playwright"]
    restart: unless-stopped
    init: true
    stop_grace_period: 30s
    shm_size: "1gb"
    command: ["npx", "-y", "playwright@1.52.0", "run-server", "--port", "3000", "--host", "0.0.0.0"]
    networks:
      - edge_network
    deploy:
      resources:
        limits:
          cpus: "1.5"
          memory: 2G
    healthcheck:
      test: ["CMD", "node", "-e", "fetch('http://127.0.0.1:3000/').then(() => process.exit(0)).catch(() => process.exit(1))"]
      interval: 30s
      timeout: 5s
      retries: 3
      start_period: 20s

  # Optional local Keycloak server for testing AUTH_PROVIDER=keycloak via:
  # AUTH_PROVIDER=keycloak docker compose --profile keycloak up -d
  keycloak:
    image: quay.io/keycloak/keycloak:26.1
    profiles: ["keycloak"]
    restart: unless-stopped
    command: ["start-dev"]
    environment:
      KC_BOOTSTRAP_ADMIN_USERNAME: ${KC_BOOTSTRAP_ADMIN_USERNAME:-admin}
      KC_BOOTSTRAP_ADMIN_PASSWORD: ${KC_BOOTSTRAP_ADMIN_PASSWORD:-change-me-dev}
    ports:
      - "${HOST_BIND_IP:-127.0.0.1}:${KEYCLOAK_PORT:-8088}:8080"
    networks:
      - lms_network
      - edge_network
    deploy:
      resources:
        limits:
          cpus: "1.0"
          memory: 1G

volumes:
  postgres-data:
  redis-data:
  file-data:

networks:
  lms_network:
    driver: bridge
    internal: true
  edge_network:
    driver: bridge
```

**Prompt:**

```text
Review my workspace root `docker-compose.yml`, `docker/postgres/init-databases.sh`, and `.env` (without printing secrets). Ensure `postgres` (`postgres:16-alpine`) and `redis` (`redis:7-alpine`) are included with healthchecks alongside the core platform services (`api`, `mcp`, `ai`, `ai-worker`, `web`, `queue`, `queue-worker`) and optional profiles (`livekit`, `playwright`, `keycloak`), then run `docker compose up -d --build` and verify all containers are healthy.
```

---

## 4. Start & Verify

Works on both **macOS** and **Windows**:

```bash
docker compose up -d --build
docker compose ps
docker compose logs -f api web
```

To enable optional profiles:

```bash
# LiveKit & AI Interview Agent
docker compose --profile livekit up -d

# Local Keycloak server (when testing AUTH_PROVIDER=keycloak)
AUTH_PROVIDER=keycloak docker compose --profile keycloak up -d

# Playwright browser server for automated UI tests
PW_TEST_CONNECT_WS_ENDPOINT=ws://playwright:3000/ docker compose --profile playwright up -d
```

To start only PostgreSQL and Redis (when running services natively):

```bash
docker compose up -d postgres redis
```

### Ports & Health Checks

| Service | Port | Endpoint |
| :--- | :--- | :--- |
| `one-web` | `8001` | `http://localhost:8001` |
| `one-api` | `8090` | `http://localhost:8090/health` |
| `one-mcp` | `8096` | `http://localhost:8096/health` |
| `one-queue` | `8097` | `http://localhost:8097/health` |
| `livekit` *(optional `--profile livekit`)* | `17880` | `http://localhost:17880/` |
| `keycloak` *(optional `--profile keycloak`)* | `8088` | `http://localhost:8088` |
| `one-ai` | `8095` (internal) | `http://localhost:8095/health` |
| `postgres` | `5432` (internal) | `postgres:5432` |
| `redis` | `6379` (internal) | `redis:6379` |

---

## 5. Run Individual Services Natively

Ensure `postgres` and `redis` are running (`docker compose up -d postgres redis`), then run your target service:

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

### `one-test`

```bash
cd one-test
npm install
npm run browsers:install
npm run typecheck
npm run lint
npm test -- --env=local --grep=@smoke
```

*(See [Testing (`one-test`)](../testing/index.md) for multi-environment flags, data-driven datasets, and AI-agent workflows.)*
