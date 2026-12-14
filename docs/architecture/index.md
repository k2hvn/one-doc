# Platform Architecture

The `one` platform connects web and mobile clients to a unified Go API (`one-api`), durable queues (`one-queue`), MCP tooling (`one-mcp`), and Python AI orchestration (`one-ai/service`).

## Topology

```{mermaid}
flowchart LR
    Web["one-web (Next.js :8001)"] --> API["one-api (Go :8090)"]
    Mob["one-mob (Flutter)"] --> API
    API --> DB[("PostgreSQL")]
    API --> Redis[("Redis :6379")]
    API --> Queue["one-queue (Go :8097)"]
    API --> AI["one-ai/service (Python :8095)"]
    API --> LiveKit["LiveKit (WebRTC :17880)"]
    AI --> MCP["one-mcp (MCP :8096)"]
    MCP --> API
    Interview["interview-agent (Python)"] --> LiveKit
    Interview --> API
    Test["one-test (Playwright)"] -.->|"E2E UI"| Web
    Test -.->|"API contracts"| API
```

## Core Principles

- **Centralized Authorization**: Permissions and `owner_id` checks are enforced in `one-api`.
- **Durable Async Work**: Background jobs, retries, cron, and DLQ run through `one-queue`.
- **Sandboxed Code Execution**: `one-api` brokers code runs to a private Judge0 instance.
- **AI Auditability**: Agent prompts and outputs are routed through `one-ai/service` and logged in AI Central Audit.
- **Multi-Environment Verification**: `one-test` validates `one-web` and `one-api` across `local`, `lan`, `sit`, and `prod` (read-only by default) using data-driven Playwright suites.
