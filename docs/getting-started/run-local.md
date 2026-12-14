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

Create `.env` in the workspace root from this minimum `.env_sample` (never commit `.env` or real secrets):

```ini
# PostgreSQL (matches local docker-compose postgres service)
DB_HOST=postgres
DB_PORT=5432
DB_USER=one
DB_PASSWORD=change-me-postgres-password
DB_SSLMODE=disable
POSTGRES_DB=one
QUEUE_DB_NAME=one_queue

# Redis
REDIS_PASSWORD=change-me-redis-password

# Auth (Keycloak OIDC)
KEYCLOAK_URL=https://auth.example.com

# Code Execution (Optional — Private Judge0)
# JUDGE0_URL=http://judge0.internal:2358
# JUDGE0_AUTH_TOKEN=change-me-judge0-token
# JUDGE0_LANGUAGE_IDS=54,62,71,63

# Security & Internal Services
FILE_ENCRYPTION_KEY=change-me-32-byte-hex-or-base64-key
AI_SERVICE_TOKEN=dev-ai-service-token
WEB_ORIGIN=http://localhost:8001
```

**Prompt:**

```text
Without printing any secret values, check if `.env` exists at the workspace root and verify all required keys (`DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_SSLMODE`, `POSTGRES_DB`, `QUEUE_DB_NAME`, `REDIS_PASSWORD`, `KEYCLOAK_URL`, `FILE_ENCRYPTION_KEY`) are set and non-empty. List only missing key names.
```

---

## 3. Complete Local `docker-compose.yml`

Save this complete `docker-compose.yml` in your workspace root to run **all** services (`postgres`, `redis`, `api`, `mcp`, `ai`, `ai-worker`, `web`, `livekit`, `interview-agent`, `queue`, `queue-worker`) locally:

```yaml
services:
  postgres:
    image: postgres:17-alpine
    restart: unless-stopped
    ports:
      - "${HOST_BIND_IP:-127.0.0.1}:${DB_PORT:-5432}:5432"
    environment:
      POSTGRES_DB: ${POSTGRES_DB:-one}
      POSTGRES_USER: ${DB_USER:?Set DB_USER in .env}
      POSTGRES_PASSWORD: ${DB_PASSWORD:?Set DB_PASSWORD in .env}
    volumes:
      - postgres-data:/var/lib/postgresql/data
    networks:
      - lms_network
      - edge_network
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $${DB_USER} -d $${POSTGRES_DB:-one}"]
      interval: 5s
      timeout: 3s
      retries: 10

  redis:
    image: redis:7-alpine
    restart: unless-stopped
    stop_grace_period: 60s
    command: ["redis-server", "--appendonly", "yes", "--maxmemory", "1gb", "--maxmemory-policy", "noeviction", "--requirepass", "${REDIS_PASSWORD:?Set REDIS_PASSWORD in .env}"]
    ports:
      - "${HOST_BIND_IP:-127.0.0.1}:6379:6379"
    environment:
      REDIS_PASSWORD: ${REDIS_PASSWORD:?Set REDIS_PASSWORD in .env}
    volumes:
      - redis-data:/data
    networks:
      - lms_network
      - edge_network
    healthcheck:
      test: ["CMD-SHELL", "redis-cli -a \"$$REDIS_PASSWORD\" ping | grep -q PONG"]
      interval: 5s
      timeout: 3s
      retries: 10

  api:
    build:
      context: ./one-api
      dockerfile: Dockerfile
    restart: unless-stopped
    stop_grace_period: 160s
    ports:
      - "${HOST_BIND_IP:-127.0.0.1}:${API_PORT:-8090}:8080"
    volumes:
      - file-data:/data/files
    env_file:
      - .env
    environment:
      APP_PORT: 8080
      INTERVIEW_RECORDING_TEMP_DIR: /data/files/interview-recording-staging
      REDIS_HOST: redis
      REDIS_PORT: 6379
      DB_HOST: ${DB_HOST:-postgres}
      DB_PORT: ${DB_PORT:-5432}
      DB_MAX_CONNS: "${DB_MAX_CONNS:-20}"
      KEYCLOAK_URL: ${KEYCLOAK_URL:?Set KEYCLOAK_URL in .env}
      JUDGE0_URL: ${JUDGE0_URL:-}
      JUDGE0_AUTH_TOKEN: ${JUDGE0_AUTH_TOKEN:-}
      JUDGE0_AUTH_HEADER: ${JUDGE0_AUTH_HEADER:-X-Auth-Token}
      JUDGE0_LANGUAGE_IDS: ${JUDGE0_LANGUAGE_IDS:-}
      JUDGE0_POLL_INTERVAL: ${JUDGE0_POLL_INTERVAL:-10s}
      NOTIFICATION_WEB_URL: ${WEB_ORIGIN:-http://localhost:8001}
      FILE_ENCRYPTION_KEY: ${FILE_ENCRYPTION_KEY:?Set FILE_ENCRYPTION_KEY in .env}
      AI_SERVICE_URL: http://ai:8095
      AI_SERVICE_TOKEN: ${AI_SERVICE_TOKEN:-dev-ai-service-token}
      QUEUE_SERVICE_URL: http://queue:8097
      LIVEKIT_URL: ${LIVEKIT_URL:-ws://localhost:${LIVEKIT_PORT:-17880}}
      LIVEKIT_INTERNAL_URL: ${LIVEKIT_INTERNAL_URL:-http://livekit:${LIVEKIT_PORT:-17880}}
      LIVEKIT_API_KEY: ${LIVEKIT_API_KEY:-devkey}
      LIVEKIT_API_SECRET: ${LIVEKIT_API_SECRET:-secret}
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
    healthcheck:
      test: ["CMD", "wget", "-qO-", "http://localhost:8080/health"]
      interval: 30s
      timeout: 10s
      retries: 3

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
      ONE_WEB_URL: ${WEB_ORIGIN:-http://localhost:8001}
      MCP_SERVER_URL: http://mcp:8096/mcp
      AI_SERVICE_TOKEN: ${AI_SERVICE_TOKEN:-dev-ai-service-token}
      WORKSPACE_ROOT: /workspace
      GEMINI_API_KEY: ${GEMINI_API_KEY:-}
      OPENAI_API_KEY: ${OPENAI_API_KEY:-}
      ANTHROPIC_API_KEY: ${ANTHROPIC_API_KEY:-}
    networks:
      - lms_network
      - edge_network
    depends_on:
      api:
        condition: service_healthy
      mcp:
        condition: service_healthy
    healthcheck:
      test: ["CMD", "curl", "-fsS", "http://localhost:8095/health"]
      interval: 30s
      timeout: 5s
      retries: 3

  ai-worker:
    <<: *ai-service
    stop_grace_period: 660s
    environment:
      <<: *ai-environment
      AI_ROLE: worker
      BUILTIN_WORKER_NODE_ENABLED: ${BUILTIN_WORKER_NODE_ENABLED:-true}
      AI_WORKER_NODE_NAME: ${AI_WORKER_NODE_NAME:-docker-compose-worker}
      AI_WORKER_NODE_MACHINE_ID: ${AI_WORKER_NODE_MACHINE_ID:-builtin-docker-compose}
    healthcheck:
      disable: true

  web:
    build:
      context: ./one-web
      dockerfile: Dockerfile
    restart: unless-stopped
    stop_grace_period: 30s
    environment:
      API_URL: http://api:8080/api/v1
      PUBLIC_API_URL: ${NEXT_PUBLIC_API_URL:-http://localhost:${API_PORT:-8090}/api/v1}
      PUBLIC_KEYCLOAK_URL: ${NEXT_PUBLIC_KEYCLOAK_URL:-${KEYCLOAK_URL:?Set KEYCLOAK_URL in .env}}
      PUBLIC_KEYCLOAK_CLIENT_ID: ${NEXT_PUBLIC_KEYCLOAK_CLIENT_ID:-${KEYCLOAK_CLIENT_ID:-one-web}}
      PUBLIC_KEYCLOAK_REALM: ${NEXT_PUBLIC_KEYCLOAK_REALM:-${KEYCLOAK_REALM:-one}}
    ports:
      - "${HOST_BIND_IP:-127.0.0.1}:${WEB_PORT:-8001}:3000"
    networks:
      - edge_network
    depends_on:
      api:
        condition: service_healthy
    healthcheck:
      test: ["CMD", "wget", "-qO-", "http://127.0.0.1:3000/api/runtime-config/"]
      interval: 30s
      timeout: 5s
      retries: 3
      start_period: 15s

  livekit:
    image: livekit/livekit-server:latest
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
    healthcheck:
      test: ["CMD-SHELL", "wget -qO- http://127.0.0.1:${LIVEKIT_PORT:-17880}/ >/dev/null 2>&1 || exit 1"]
      interval: 30s
      timeout: 5s
      retries: 3

  interview-agent:
    build:
      context: ./one-ai/service/interview_agent
      dockerfile: Dockerfile
    restart: unless-stopped
    stop_grace_period: 60s
    environment:
      ONE_API_URL: http://api:8080/api/v1
      INTERVIEW_AGENT_SECRET: ${INTERVIEW_AGENT_SECRET:-${AI_SERVICE_TOKEN:-dev-ai-service-token}}
      LIVEKIT_URL: ${LIVEKIT_URL:-ws://livekit:${LIVEKIT_PORT:-17880}}
      LIVEKIT_DOCKER_HOST: livekit
      LIVEKIT_API_KEY: ${LIVEKIT_API_KEY:-devkey}
      LIVEKIT_API_SECRET: ${LIVEKIT_API_SECRET:-secret}
      LIVEKIT_AGENT_NAME: ${LIVEKIT_AGENT_NAME:-ai-interviewer}
      STT_PROVIDER: ${STT_PROVIDER:-whisper}
      GEMINI_API_KEY: ${GEMINI_API_KEY:-}
      OPENAI_API_KEY: ${OPENAI_API_KEY:-}
      ANTHROPIC_API_KEY: ${ANTHROPIC_API_KEY:-}
    networks:
      - lms_network
      - edge_network
    depends_on:
      api:
        condition: service_healthy
      livekit:
        condition: service_healthy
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
      DB_HOST: ${DB_HOST:-postgres}
      DB_PORT: ${DB_PORT:-5432}
      DB_USER: ${DB_USER:?Set DB_USER in .env}
      DB_PASSWORD: ${DB_PASSWORD:?Set DB_PASSWORD in .env}
      DB_SSLMODE: ${DB_SSLMODE:-disable}
      QUEUE_DB_NAME: ${QUEUE_DB_NAME:?Set QUEUE_DB_NAME in .env}
      REDIS_HOST: redis
      REDIS_PORT: 6379
      REDIS_PASSWORD: ${REDIS_PASSWORD:?Set REDIS_PASSWORD in .env}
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
    env_file:
      - .env
    environment:
      PORT: 8097
      QUEUE_ROLE: worker
      DB_HOST: ${DB_HOST:-postgres}
      DB_PORT: ${DB_PORT:-5432}
      DB_USER: ${DB_USER:?Set DB_USER in .env}
      DB_PASSWORD: ${DB_PASSWORD:?Set DB_PASSWORD in .env}
      DB_SSLMODE: ${DB_SSLMODE:-disable}
      QUEUE_DB_NAME: ${QUEUE_DB_NAME:?Set QUEUE_DB_NAME in .env}
      REDIS_HOST: redis
      REDIS_PORT: 6379
      REDIS_PASSWORD: ${REDIS_PASSWORD:?Set REDIS_PASSWORD in .env}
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
Review my workspace root `docker-compose.yml` and `.env` (without printing secrets). Ensure `postgres` (`postgres:17-alpine`) and `redis` (`redis:7-alpine`) are included with healthchecks alongside all platform services (`api`, `mcp`, `ai`, `ai-worker`, `web`, `livekit`, `interview-agent`, `queue`, `queue-worker`), then run `docker compose up -d --build` and verify all containers are healthy.
```

---

## 4. Start & Verify

Works on both **macOS** and **Windows**:

```bash
docker compose up -d --build
docker compose ps
docker compose logs -f api web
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
| `livekit` | `17880` | `http://localhost:17880/` |
| `postgres` | `5432` | `localhost:5432` |
| `redis` | `6379` | `localhost:6379` |
| `one-ai` | `8095` (internal) | `http://localhost:8095/health` |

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
