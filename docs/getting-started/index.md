# Getting Started

Prepare your local environment and run the **`one` platform** locally.

## Workspace Layout

Clone each repository side-by-side under one root directory (e.g., `~/one/`):

```text
one/
├── .env                  # Local env vars (never committed)
├── docker-compose.yml    # Full local stack
├── build.sh / build.ps1  # Build & deploy scripts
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

1. **Docker Compose (Full Stack)**: Runs `redis`, `api`, `mcp`, `ai`, `ai-worker`, `web`, `livekit`, `interview-agent`, `queue`, and `queue-worker` together.
2. **Native Dev**: Run backing services in Docker and launch only the service you are editing directly on your host.

```{toctree}
:maxdepth: 2
:caption: Setup Steps

tool-setup
run-local
```
