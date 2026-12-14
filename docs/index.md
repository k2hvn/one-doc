# one Platform Documentation

Documentation for the **`one` platform** — a multi-repository system covering web, mobile, API, AI orchestration, durable queues, MCP tooling, and Kubernetes deployment.

## Repositories

| Repository | Stack | Purpose | Branch |
| :--- | :--- | :--- | :--- |
| `one-api` | Go `1.27.3` | REST API, auth, WebRTC/LiveKit & Queue callbacks | `master` |
| `one-web` | Next.js + React + MUI (`Node >=26 <27`) | Web portal | `master` |
| `one-mob` | Flutter (`Dart >=3.2.0 <4.0.0`) | Mobile app | `master` |
| `one-ai` | Python `>=3.11` | AI orchestration (`service/`) & interview agent | `init` |
| `one-mcp` | Python `>=3.11` | MCP server for platform tools | `master` |
| `one-queue` | Go `1.26.0` | Durable jobs, batches, cron, broker & DLQ | `master` |
| `one-cli` | Go `1.24` | Platform CLI | `master` |
| `one-test` | TypeScript + Playwright + Zod | Multi-env, data-driven E2E & API test suite | `init` |
| `one-charts` | Helm | Kubernetes charts (`charts/one`) | `init` |
| `one-doc` | Sphinx (`sphinx_rtd_theme`) | Platform documentation | `init` |

```{toctree}
:maxdepth: 2
:caption: Contents

getting-started/index
architecture/index
testing/index
```
