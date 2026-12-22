# `one` Platform Architecture

The **`one` platform** serves as the **AI Factory** (AI Central), providing agent hosting, skills, worker nodes, prompt auditing, external integrations, durable job queues, and project workflow orchestration. Downstream systems such as standalone **LMS** (`lms/`) consume `one` AI agents over HTTP via External Invoke (`/api/v1/ai/external/agents/:slug/invoke`) or A2A (`/api/v1/a2a/agents/:slug`).

```mermaid
flowchart LR
    Web["one-web"] --> API["one-api"]
    Mob["one-mob"] --> API
    LMS["Standalone LMS (lms/)"] -->|"External Invoke / A2A<br/>X-Agent-API-Key"| API
    API --> AI["one-ai / one-ai-go"]
    API --> Queue["one-queue"]
    AI --> MCP["one-mcp"]
    AI --> LLM["LLM Providers / CLI"]
    API --> DB[("PostgreSQL")]
    API --> Redis[("Redis")]
    Queue --> QueueDB[("one_queue DB")]
```
