# Run Platform Locally

After installing the required tools from [Tool Setup](tool-setup.md), follow these steps to clone the repositories, configure environment variables, and run the `one` platform on your machine.

---

## 1. Clone Component Repositories

Create a workspace root directory (for example, `~/one`) and clone the component repositories side-by-side:

```bash
mkdir -p ~/one && cd ~/one

git clone https://github.com/k2hvn/one-ai.git
git clone https://github.com/k2hvn/one-api.git
git clone https://github.com/k2hvn/one-web.git
git clone https://github.com/k2hvn/one-mcp.git
git clone https://github.com/k2hvn/one-queue.git
git clone https://github.com/k2hvn/one-cli.git
git clone https://github.com/k2hvn/one-mob.git
git clone https://github.com/k2hvn/one-doc.git
```

=== "Workspace Setup Prompt (Clone & Verify)"

    ```text
    In my workspace root directory, verify which `one-*` repositories (`one-ai`, `one-api`, `one-web`, `one-mcp`, `one-queue`, `one-cli`, `one-mob`, `one-doc`) are already cloned, clone any missing ones from `https://github.com/k2hvn/<repo>.git`, and confirm each repo is on its default branch (`init` for `one-ai` and `one-doc`, `master` for the rest).
    ```

---

## 2. Configure `.env`

`docker-compose.yml` reads environment variables from `.env` in the workspace root. Never commit `.env` or print secret values.

Required variables in `.env` include:

| Variable | Purpose |
| :--- | :--- |
| `REDIS_PASSWORD` | Password for the local `redis` container |
| `DB_HOST`, `DB_PORT` | PostgreSQL host and port (default `5432`) plus DB credentials used by `one-api` |
| `KEYCLOAK_URL` | OIDC / Keycloak issuer URL |
| `JUDGE0_URL`, `JUDGE0_AUTH_TOKEN`, `JUDGE0_LANGUAGE_IDS` | Code execution sandbox configuration |
| `FILE_ENCRYPTION_KEY` | Encryption key for stored files in `one-api` |
| `AI_SERVICE_TOKEN` | Shared internal service token (defaults to `dev-ai-service-token` in Compose) |
| `WEB_ORIGIN` | Allowed web origin (e.g. `http://localhost:8001` or `http://localhost:3001`) |

=== "Env Check Prompt (Safe Verification)"

    ```text
    Without printing any secret values or full `.env` contents, check whether `.env` exists at the workspace root and verify that all required keys referenced by `docker-compose.yml` (`REDIS_PASSWORD`, `DB_HOST`, `KEYCLOAK_URL`, `JUDGE0_URL`, `JUDGE0_AUTH_TOKEN`, `JUDGE0_LANGUAGE_IDS`, `FILE_ENCRYPTION_KEY`) are defined and non-empty. List only the names of any missing keys.
    ```

---

## 3. Start the Full Stack with Docker Compose

From the workspace root (`~/one`):

```bash
docker compose up -d --build
```

Or using the root helper script:

```bash
./build.sh --compose-only
```

### Local Service Ports & Health Checks

| Service | Host Port | Health / Entrypoint |
| :--- | :--- | :--- |
| `one-web` | `8001` | `http://localhost:8001` |
| `one-api` | `8090` | `http://localhost:8090/health` |
| `one-mcp` | `8096` | `http://localhost:8096/health` |
| `one-queue` | `8097` | `http://localhost:8097/health` |
| `livekit` | `17880` | `http://localhost:17880/` |
| `one-ai` | `8095` (internal) | Container healthcheck on `http://localhost:8095/health` |

Check container status and logs:

```bash
docker compose ps
docker compose logs -f api web
```

---

## 4. Run Individual Services Natively (Dev Mode)

When actively editing a single component, you can run its dev server directly on your host:

=== "one-web (Next.js)"

    ```bash
    cd one-web
    npm ci
    npm run dev
    # Runs on http://localhost:3001
    ```

=== "one-api (Go)"

    ```bash
    cd one-api
    make build
    go test ./...
    ```

=== "one-queue & one-cli (Go)"

    ```bash
    cd one-queue && go vet ./... && go test ./...
    cd ../one-cli && go vet ./... && go test ./... && go build -o /dev/null .
    ```

=== "one-mcp & one-ai (Python)"

    ```bash
    cd one-mcp && python3 -m unittest discover -s tests -v
    cd ../one-ai && python3 -m compileall -q service/src service/interview_agent
    python3 -m unittest discover -s service/tests -v
    ```

=== "one-mob (Flutter)"

    ```bash
    cd one-mob
    flutter pub get
    flutter analyze
    flutter test
    ```

=== "Local Run Prompt"

    ```text
    Help me start the `one` platform locally using `docker compose up -d --build` (or start only the specific service I am working on), then verify the health endpoints (`8090/health`, `8096/health`, `8097/health`, and `8001`) and summarize any errors from `docker compose logs` without printing secrets.
    ```
