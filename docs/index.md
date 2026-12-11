# one Platform Documentation

Welcome to **`one-doc`**, the dedicated documentation site for the **`one` platform** — a multi-repository platform covering web, mobile, API, AI orchestration, durable job queues, MCP tooling, and Kubernetes deployment.

## Platform Repositories

| Repository | Stack | Purpose | Default Branch |
| :--- | :--- | :--- | :--- |
| `one-api` | Go (`1.27.3`) | Core REST API, auth, business logic, WebRTC/LiveKit & Queue callbacks | `master` |
| `one-web` | Next.js + React + MUI (`Node >=26 <27`) | Web portal for learners, instructors, and admins | `master` |
| `one-mob` | Flutter + Riverpod (`Dart >=3.2.0 <4.0.0`) | Cross-platform mobile app | `master` |
| `one-ai` | Python (`>=3.11`) | AI agent orchestration (`service/`) and interview agent (`service/interview_agent/`) | `init` |
| `one-mcp` | Python (`>=3.11`) | Model Context Protocol (MCP) server for platform tools | `master` |
| `one-queue` | Go (`1.26.0`) | Durable jobs, batches, cron, broker, and DLQ service | `master` |
| `one-cli` | Go (`1.24`) | Command-line interface for platform operations | `master` |
| `one-charts` | Helm | Kubernetes Helm charts (`charts/one`) for `sit` and `prod` | `init` |
| `one-doc` | Sphinx (`sphinx_rtd_theme`) | Platform documentation (Read the Docs & GitHub Pages) | `init` |

```{toctree}
:maxdepth: 2
:caption: Contents

getting-started/index
architecture/index
contributing
```
