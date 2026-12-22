# `one` Platform Documentation

Documentation for the **`one` platform** — focused on **AI Central (AI Factory)**, Project Management, Durable Queue, and shared platform services (Auth/OIDC, CP, Files, Notifications, Translator).

> [!NOTE]
> LMS apps and features (Courses, Enrollments, Quizzes, Questions, Attempts, Challenges, CodeShare, Diagrams app, Todos/Groups, Billing/Invoices, and Interviews) have been offloaded to the standalone **`lms/`** system, which consumes AI agents hosted by `one` via External Invoke / A2A APIs.

## Repositories

| Repository | Stack | Purpose | Branch |
| :--- | :--- | :--- | :--- |
| `one-api` | Go `1.27.3` | REST API for AI Central, A2A, External Agent Invoke, Projects, Queue, Auth/CP, Files, Notifications & Translator | `master` |
| `one-web` | Next.js + React + MUI (`Node >=26 <27`) | Web portal for AI Central, Projects, Queue, Files, Translator, CP, and Me | `master` |
| `one-mob` | Flutter (`Dart >=3.2.0 <4.0.0`) | Mobile app (Auth, Dashboard, Notifications, Profile, Settings) | `master` |
| `one-ai` | Python `>=3.11` | AI orchestration (`service/`) | `init` |
| `one-mcp` | Python `>=3.11` | MCP server for platform tools | `master` |
| `one-queue` | Go `1.26.0` | Durable jobs, batches, cron, broker & DLQ | `master` |
| `one-test` | TypeScript + Playwright + Zod | E2E & API test suite for AI Central, Auth, CP, Platform, Queue | `init` |
| `one-charts` | Helm | Kubernetes charts (`charts/one`) | `init` |
| `one-doc` | Sphinx (`sphinx_rtd_theme`) | Platform documentation | `init` |

```{toctree}
:maxdepth: 2
:caption: Contents

getting-started/index
architecture/index
testing/index
```
