# Getting Started

This guide walks you through preparing your local machine and running the **`one` platform** locally.

## How the Workspace Is Organized

Each `one` component is an independent Git repository checked out **side-by-side** under a single workspace root directory (for example, `~/one/`):

```text
one/
├── .env                  # Local environment configuration (never committed)
├── docker-compose.yml    # Full local stack orchestration
├── build.sh / build.ps1  # Build and deploy helper scripts
├── one-ai/               # Python AI service & interview agent + workspace root files
├── one-api/              # Go backend API
├── one-web/              # Next.js web application
├── one-mob/              # Flutter mobile application
├── one-mcp/              # MCP server
├── one-queue/            # Durable job queue service
├── one-cli/              # Platform CLI
└── one-doc/              # This documentation repository
```

## Two Ways to Run Locally

1. **Full Stack via Docker Compose (Recommended first run)**
   Runs `redis`, `api`, `mcp`, `ai`, `ai-worker`, `web`, `livekit`, `interview-agent`, `queue`, and `queue-worker` together with health checks and internal networking.
   - **Minimum tools needed**: **Git**, **Docker & Docker Compose**, and an external or local **PostgreSQL** + **Keycloak** + **Judge0** endpoint configured in `.env`.
2. **Native Service Development (Fast edit-reload loop)**
   Run infrastructure (`redis`, `livekit`, etc.) in Docker and run the service you are actively developing natively (Go for `one-api`/`one-queue`/`one-cli`, Node.js for `one-web`, Python for `one-ai`/`one-mcp`, Flutter for `one-mob`).

```{toctree}
:maxdepth: 2
:caption: Setup Steps

tool-setup
run-local
```
