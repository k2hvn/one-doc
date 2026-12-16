# Getting Started

Prepare your local environment and run the **`one` platform** locally.

## Workspace Layout

Clone each repository side-by-side under one root directory (e.g., `~/one/`):

```text
one/
├── .env                              # Local env vars (never committed)
├── docker-compose.yml                # Full local stack
├── docker/postgres/init-databases.sh # Creates queue DB on first Postgres startup
├── build.sh / build.ps1              # Build & deploy scripts
├── one-ai/
├── one-api/
├── one-web/
├── one-mob/
├── one-mcp/
├── one-queue/
├── one-cli/
├── one-test/
└── one-doc/
```

## Run Modes

1. **Docker Compose (Full Stack)**: Runs `postgres`, `redis`, `api`, `mcp`, `ai`, `ai-worker`, `web`, `queue`, and `queue-worker` by default, with optional profiles for `livekit` (`livekit`, `interview-agent`), `playwright`, and `keycloak`.
2. **Native Dev**: Run backing services in Docker and launch only the service you are editing directly on your host.

```{toctree}
:maxdepth: 2
:caption: Setup Steps

tool-setup
run-local
```
