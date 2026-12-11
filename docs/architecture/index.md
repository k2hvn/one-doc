# Platform Architecture Overview

The `one` platform is structured as a set of focused repositories that communicate through a unified Go API (`one-api`), durable queues (`one-queue`), MCP tooling (`one-mcp`), and Python AI orchestration (`one-ai/service`).

## High-Level Topology

```mermaid
flowchart LR
    Web["one-web<br/>(Next.js :8001)"] --> API["one-api<br/>(Go REST API :8090)"]
    Mob["one-mob<br/>(Flutter)"] --> API
    API --> DB[("PostgreSQL")]
    API --> Redis[("Redis :6379")]
    API --> Queue["one-queue<br/>(Go Jobs :8097)"]
    API --> AI["one-ai/service<br/>(Python :8095)"]
    API --> LiveKit["LiveKit<br/>(WebRTC :17880)"]
    AI --> MCP["one-mcp<br/>(MCP Server :8096)"]
    MCP --> API
    Interview["interview-agent<br/>(Python)"] --> LiveKit
    Interview --> API
```

## Core Design Principles

- **Centralized Authorization**: Permissions and ownership (`owner_id`) are enforced in `one-api` middleware and handlers.
- **Durable Async Work**: Background jobs, retries, cron schedules, and DLQ handling run through `one-queue` rather than ad-hoc timers.
- **Sandboxed Code Execution**: `one-api` brokers code execution requests to a private Judge0 instance; clients never call Judge0 directly.
- **AI Auditability**: Agent prompts and outputs are routed through `one-ai/service` and tracked via AI Central Audit.
