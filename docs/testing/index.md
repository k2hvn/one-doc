# Testing (`one-test`)

`one-test` is the Playwright E2E and API test automation suite for the **`one` platform** (`one-web` and `one-api`). It is designed for multi-environment validation, data-driven coverage, and AI-agent workflows (**Planner -> Generator -> Healer**).

---

## Quick Start

```bash
cd one-test
npm install
npm run browsers:install
cp .env.example .env.local
```

Validate types, lint rules, and test discovery without hitting a live server:

```bash
npm run typecheck
npm run lint
npm run test:list -- --env=local
```

---

## Multi-Environment Switching

Switch target environments with a single `--env=<name>` flag (or `ENV=<name>`):

| Environment | Web Base URL | API Base URL | Read-Only Guardrail |
| :--- | :--- | :--- | :--- |
| `local` *(default)* | `http://localhost:3001` | `http://10.68.1.7:8090` | No |
| `lan` | `http://10.68.1.7:8001` | `http://10.68.1.7:8090` | No |
| `sit` | `https://sit.k2h.vn` | `https://api-sit.k2h.vn` | No |
| `prod` | `https://k2h.vn` | `https://api.k2h.vn` | **Yes** (`@mutating` tests auto-skipped) |

### Common Commands

```bash
# Run against a specific environment
npm test -- --env=local
npm test -- --env=lan --grep=@smoke
npm test -- --env=sit --project=api
npm test -- --env=prod --grep=@smoke

# Shorthand scripts
npm run test:local
npm run test:lan
npm run test:sit
npm run test:prod

# Override UI locale (default: en)
npm test -- --env=sit --locale=vi --grep=@smoke

# Open HTML report
npm run report
```

Optional environment-specific `.env.<env>` files (e.g., `.env.sit`, `.env.local`) are loaded automatically when present and are gitignored. Never commit real credentials or `.auth/*.json` files.

---

## Architecture

```text
one-test/
├── AGENTS.md                  # AI-agent authoring, locator, and healing rules
├── playwright.config.ts       # Multi-env & multi-project Playwright config
├── scripts/
│   └── run-tests.mjs          # CLI wrapper adding --env / --locale / --allow-mutations flags
├── specs/                     # Markdown test plans (Planner -> Generator -> Healer)
├── src/
│   ├── config/                # Zod-validated environment presets & dotenv loader
│   ├── api/                   # Typed APIRequestContext client & domain API helpers
│   ├── pages/                 # Page Objects & reusable UI components
│   ├── fixtures/              # Custom Playwright fixtures (envConfig, apiClient, pages, safety guards)
│   ├── data/
│   │   ├── datasets/          # JSON / CSV data-driven test matrices
│   │   ├── overrides/         # Per-environment dataset overrides (e.g., prod.json)
│   │   ├── schemas/           # Zod schemas validating test data at load time
│   │   ├── factories/         # Worker-safe unique test entity generators
│   │   └── loader.ts          # Generic dataset loader with override merging
│   └── utils/                 # Auth storageState paths & standardized tags
└── tests/
    ├── seed.spec.ts           # Canonical seed spec for AI Test Agents
    ├── setup/                 # Auth storageState setup per environment
    ├── smoke/                 # Data-driven UI smoke tests
    └── api/                   # Data-driven API health & contract tests
```

---

## Data-Driven & AI-Agent Best Practices

- **Shared Fixtures**: Always import `test` and `expect` from `@fixtures/index` so specs automatically receive `envConfig`, `apiClient`, Page Objects, and `requireWritableEnv()`.
- **Accessibility-First Locators**: Prefer `getByRole`, `getByLabel`, `getByPlaceholder`, `getByText`, and `getByTestId` over brittle CSS class selectors.
- **No Arbitrary Waits**: `page.waitForTimeout` is blocked by ESLint; use Playwright web-first assertions.
- **Data-Driven Matrices**: Put static test cases in `src/data/datasets/*.json` (or `.csv`), validate them with Zod schemas in `src/data/schemas/`, and store environment differences in `src/data/overrides/<env>.json`.
- **AI-Agent Workflow**:
  1. **Plan**: Document scenarios in `specs/<feature>-plan.md`.
  2. **Seed**: Use `tests/seed.spec.ts` to bootstrap the browser against the active `ENV`.
  3. **Generate**: Add Page Objects, datasets, and tagged specs (`@smoke`, `@regression`, `@api`, `@ui`, `@readonly`, `@mutating`).
  4. **Verify & Heal**: Run `npm run typecheck`, `npm run lint`, and targeted `npm test -- --env=<env>`, inspecting `test-results/results.json` and traces for failures.

**Prompt:**

```text
In `one-test/`, read `AGENTS.md`, run `npm run typecheck`, `npm run lint`, and `npm test -- --env=sit --grep=@smoke`. Report any failures with the failing spec, environment, and root cause from `test-results/results.json`.
```
