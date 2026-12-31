# Nguyễn Thiên Định — Software Engineer Portfolio & Interactive Engineering Labs

Live Portfolio (GitHub Pages): **https://nguyenthiendinh0973-max.github.io/portfolio/**

- **Positioning:** Software Engineer — Application Development & System Integration
- **Core Competencies:**
  1. Cross-platform Application Development (`Flutter & Dart`, `ReactJS`, `C# .NET`)
  2. Backend & Database Engineering (`Node.js/Express`, `PHP/Laravel`, `MySQL`, `SQL Server`, `JWT/SSO/RBAC`)
  3. System Integration & Automation (`VNPay/Stripe HMAC Webhooks`, `ESP32`, `PLC`, `MQTT`, `WebSockets`, `Modbus`, `Google Apps Script`)
  4. Deployment & Infrastructure (`Linux VPS`, `Nginx SSL`, `Codemagic CI/CD`, `Windows Installer`, `Git PR`, `QA/QC`, `Docker basics`)
- **ATS Resumes:** [English CV (PDF)](cv/CV_NguyenThienDinh_Software_Engineer.pdf) · [Vietnamese CV (PDF)](cv/CV_NguyenThienDinh_Software_Engineer_VI.pdf)

---

## 1. Project Overview & Problem Statement

Recruiters and engineering leads often see resumes listing broad technology stacks without verifiable proof of implementation depth, architecture thinking, or separation between simulation and production code.

This repository serves two purposes:
1. **Recruiter-Ready Portfolio & Bilingual ATS Resumes (VI/EN):** Presents verified career milestones, a 60-second **Recruiter Quick View**, and downloadable EN/VI PDF resumes generated deterministically via [build_unified_cv.py](build_unified_cv.py).
2. **Client-Side Interactive Engineering Labs & Independent Personal Projects:** Six zero-backend browser tools (`LIVE EXECUTION` vs `SIMULATION` labeled) plus full technical documentation for **SafeVault** (independent offline-first Flutter password manager) and independent engineering demos (Database, Backend, IoT, Automation).

---

## 2. Technical Stack

- **Frontend / Portfolio UI:** Semantic HTML5, pre-compiled static Tailwind CSS (`styles.css`), Vanilla ES6+ JavaScript, Lucide Icons, Web Crypto API (`crypto.subtle`), `performance.now()` CPU benchmarking.
- **Offline / PWA:** Web App Manifest (`manifest.webmanifest`) + Service Worker (`sw.js`) caching core static assets and Interactive Labs for offline use.
- **CV Generation Pipeline:** Python (`pypdf`, `pypdfium2`) + Headless Chrome `--print-to-pdf`.
- **Hosting & CI:** GitHub Pages (`0 VND` hosting cost) + GitHub Actions QA workflow (`.github/workflows/qa.yml`).

---

## 3. Architecture & Data Flow

```mermaid
flowchart LR
  User["Recruiter / Engineer Browser"] -->|"Static HTTPS / Offline SW Cache"| UI["index.html + styles.css"]
  UI -->|"60s Summary"| RV["Recruiter Quick View Modal"]
  UI -->|"Client-Side Only (Zero Upload)"| Labs["6 Interactive Engineering Labs"]
  Labs -->|"LIVE EXECUTION"| Live["JSON Optimizer / 50K Big-O / HMAC-SHA256 / JWT Decode"]
  Labs -->|"SIMULATION"| Sim["SQL Plan Estimator / RBAC Matrix / MQTT Wildcard & Alert"]
  UI -->|"Optional BYOK (Admin Password + LocalStorage)"| Gemini["Gemini API / GAS Backend"]
  UI -->|"Download"| CV["EN & VI ATS PDFs"]
```

- **Strict Client-Side Privacy:** All 6 Interactive Engineering Labs execute 100% locally in browser memory. No lab input is ever transmitted to a server, and no account is required.
- **Zero Secrets in Source Code:** No API keys or live secrets are stored in `index.html` or `Code.gs`. Optional chatbot live-AI mode reads either the user's browser `localStorage` (gated by an admin SHA-256 password check) or Google Apps Script `PropertiesService`.

---

## 4. Technical Documentation Index

- **[SafeVault Architecture & Security Specification](docs/SAFEVAULT_ARCHITECTURE.md)** — Flutter Offline-First Password Manager: Argon2id KEK, 256-bit DEK wrapping, 120-bit Recovery Key, AES-256-GCM Drift/SQLite schema, lost-device handling, security test matrix, and Android APK guide.
- **[Independent Engineering Demos & Portfolio Guide](docs/PORTFOLIO_AND_DEMOS.md)** — Detailed design, sequence diagrams, API/rule specs, and test guides for the 4 independent demos (Database Engineering, Backend Engineering, IoT Engineering, Automation).

---

## 5. Installation, Usage & Testing Guide

### Local Preview
Serve the repository root with any static HTTP server (required for Service Worker & `manifest.webmanifest`):
```bash
python -m http.server 8080
```
Then open `http://localhost:8080/`.

### Automated Quality & Security Checks
Run the automated QA verification suite (validates JSON-LD, 180+ VI/EN i18n keys, zero secrets, valid local links/assets, PWA manifest/SW, and Interactive Lab handlers):
```bash
python tests/verify_portfolio.py
```

### Rebuild EN & VI ATS CV PDFs
Requires Python (`pypdf`, `pypdfium2`) and Google Chrome:
```bash
python build_unified_cv.py
```

---

## 6. Known Limitations & Future Improvements

- **Known Limitations:**
  - The SQL Execution Plan Analyzer and MQTT Engine run client-side rule simulations rather than connecting to a live MySQL instance or MQTT broker (explicitly badged `SIMULATION` in the UI).
  - Static Tailwind (`styles.css`) is pre-compiled; adding brand-new Tailwind utility classes requires either rebuilding Tailwind or adding rules in `index.html`'s `<style>` block.
- **Future Improvements:**
  - Add dedicated standalone GitHub repositories with unit/widget test suites for SafeVault and the C# .NET / MQTT gateway simulator.
  - Add automated Playwright/Lighthouse CI step once Node tooling is added to the workflow.
