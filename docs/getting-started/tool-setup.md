# Tool Setup

Install and verify each required tool **one by one**. Copy a prompt into your AI assistant or run the check command directly (works on **macOS** and **Windows**).

> PostgreSQL and Redis do **not** need to be installed locally — they run via Docker Compose in [Run Platform Locally](run-local.md).

---

## All-in-One Setup

Use this single prompt to check, install, and verify all **mandatory** tools (Sections 1–5), with optional flags for **Mobile** (Section 6) and **Kubernetes** (Section 7) on **macOS** or **Windows**.

**Prompt:**

```text
Check and set up tools for the `one` platform on my OS (macOS / Windows):

Mandatory:
1. Git (`git --version`), GitHub CLI (`gh --version`), and `git config user.name` / `user.email`
2. Docker & Docker Compose v2 (`docker --version`, `docker compose version`, `docker info`)
3. Go 1.27.x (`go version`), `make --version`, and Poppler (`pdftotext`, `pdftohtml`, `pdfimages` via `which` on macOS or `where.exe` on Windows)
4. Node.js >=26 <27 (`node -v`, `npm -v`)
5. Python >=3.11 (3.14 recommended), `pip`, and `venv` (`python3` on macOS / `python` or `py -3` on Windows)

Optional (ask me if I want to include these):
6. Mobile (`one-mob`): Flutter & Dart >=3.2.0 <4.0.0, Android Studio/SDK/JDK (`adb`, `java`, `flutter doctor --android-licenses`), and on macOS Xcode + CocoaPods (`xcodebuild`, `pod`)
7. Kubernetes (`one-charts`): `helm version` and `kubectl version --client`

For each missing or out-of-range tool, give or run the exact install command for my OS (Homebrew on macOS / winget, choco, or fnm on Windows), then re-verify all checks succeed. Do not install PostgreSQL or Redis locally (they run in Docker Compose), and do not print any tokens or secrets.
```

---

## 1. Git & GitHub CLI (`gh`)

Required by all repositories.

```bash
git --version
gh --version
```

**Prompt:**

```text
Check if `git` and `gh` are installed and print their versions. If missing, give or run the install command for my OS (macOS Homebrew / Windows winget), verify both commands succeed, and check `git config user.name` and `git config user.email`. Do not print any tokens or secrets.
```

---

## 2. Docker & Docker Compose

Required for `docker-compose.yml`, PostgreSQL/Redis containers, and container builds.

```bash
docker --version
docker compose version
docker info
```

**Prompt:**

```text
Check if Docker and Docker Compose v2 (`docker compose version`) are installed and the daemon is running (`docker info`). If missing, guide me to install and start Docker Desktop (or OrbStack on macOS), then verify with `docker run --rm hello-world`.
```

---

## 3. Go, Make & Poppler

Required by `one-api` (`go 1.27.3`, `make`, Poppler for PDF imports), `one-queue` (`go 1.26.0`), and `one-cli` (`go 1.24`).

**macOS (zsh/bash):**

```bash
go version && make --version && which pdftotext pdftohtml pdfimages
```

**Windows (PowerShell):**

```powershell
go version; make --version; where.exe pdftotext pdftohtml pdfimages
```

**Prompt:**

```text
Check `go version`, `make --version`, and Poppler (`pdftotext`, `pdftohtml`, `pdfimages`). Install or upgrade Go to 1.27.x and install `make` and Poppler (`brew install poppler` on macOS / `winget` or `choco` on Windows) if missing, then verify all binaries are on PATH.
```

---

## 4. Node.js & npm

Required by `one-web` (`node >=26 <27` in `one-web/package.json`) and `one-test` (Playwright E2E & API suite).

```bash
node -v
npm -v
```

**Prompt:**

```text
Check `node -v` and `npm -v`. `one-web` requires Node.js `>=26 <27`. If missing or out of range, install and switch to Node 26 (e.g., via `nvm` / `fnm` on macOS or `nvm-windows` / `fnm` on Windows), then verify `node -v` and `npm -v`.
```

---

## 5. Python 3.11+

Required by `one-ai/service`, `one-mcp`, and `one-doc`.

**macOS (zsh/bash):**

```bash
python3 --version && python3 -m pip --version
```

**Windows (PowerShell):**

```powershell
python --version; python -m pip --version
```

**Prompt:**

```text
Check Python (`python3` on macOS / `python` or `py -3` on Windows), `pip`, and `venv`. `one-ai/service` and `one-mcp` require Python >=3.11 (3.14 recommended). Install Python 3.14 if missing or older, then verify.
```

---

## 6. Mobile Tools (`one-mob`, Optional)

Required only for building and running `one-mob` (`sdk: '>=3.2.0 <4.0.0'`).

**All-in-One Mobile Prompt:**

```text
Check all mobile development tools for `one-mob` on my OS (macOS / Windows):
1. Flutter & Dart SDK (`flutter --version`, `dart --version`, Dart >=3.2.0 <4.0.0)
2. Android Studio / Android SDK, platform-tools (`adb version`), JDK (`java -version`), and accepted Android licenses (`flutter doctor --android-licenses`)
3. On macOS only: Xcode (`xcodebuild -version`) and CocoaPods (`pod --version`)

Run `flutter doctor -v`, guide me through installing or fixing any missing mobile toolchain component for my OS, and verify `flutter doctor` passes for my target platform(s).
```

### 6.1 Flutter & Dart SDK

```bash
flutter --version
dart --version
flutter doctor
```

**Prompt:**

```text
Check `flutter --version`, `dart --version`, and `flutter doctor`. If missing, guide me to install Flutter (Dart >=3.2.0 <4.0.0) for my OS (macOS Homebrew / Windows winget or ZIP) and add it to PATH.
```

### 6.2 Android Studio, Android SDK & JDK

Required for Android builds and emulators on **macOS** and **Windows**.

```bash
java -version
adb version
flutter doctor --android-licenses
```

**Prompt:**

```text
Check `java -version`, `adb version`, and `flutter doctor` Android toolchain status. Help me install Android Studio + Android SDK + Command-line Tools for my OS (macOS / Windows), set `ANDROID_HOME` if needed, and accept licenses via `flutter doctor --android-licenses`.
```

### 6.3 Xcode & CocoaPods (macOS Only)

Required for iOS builds and simulators (`one-mob/ios/Podfile`).

```bash
xcodebuild -version
pod --version
```

**Prompt:**

```text
On macOS, check `xcodebuild -version`, `xcode-select -p`, and `pod --version` (CocoaPods). If missing or misconfigured, guide me to install Xcode Command Line Tools, run `sudo xcodebuild -runFirstLaunch`, and install CocoaPods (`brew install cocoapods`), then verify `flutter doctor` shows Xcode and CocoaPods ready.
```

---

## 7. Helm & kubectl (Optional)

Required only for `one-charts` template validation.

```bash
helm version
kubectl version --client
```

**Prompt:**

```text
Check if `helm` and `kubectl` are installed (`helm version`, `kubectl version --client`). Install any missing tool for my OS (macOS / Windows) and verify both succeed.
```
