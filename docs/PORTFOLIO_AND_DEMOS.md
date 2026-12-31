# Independent Engineering Demos & Portfolio Architecture

> **Scope Notice:** All interactive tools and demos in this portfolio are **100% independent** implementations built solely for technical demonstration. No proprietary company source code, customer data, or internal enterprise assets are reused.

---

## 1. Overview of Independent Demos

| Domain | Demo in Portfolio | Execution Mode | Core Principle Demonstrated |
|---|---|---|---|
| **Database Engineering** | SQL Execution Plan & Index Analyzer + 50K Big-O Benchmark | `SIMULATION` (SQL) / `LIVE EXECUTION` (50K Big-O) | Anti-pattern detection (`SELECT *`, missing `LIMIT`, leading wildcard), composite index ordering (`WHERE` → `ORDER BY`), and `O(n×m)` vs `O(1)` hash join CPU profiling. |
| **Backend Engineering** | JWT & RBAC Inspector + Webhook HMAC-SHA256 Signer/Verifier | `LIVE EXECUTION` (JWT Decode & `crypto.subtle` HMAC) / `SIMULATION` (RBAC routes) | Base64URL header/payload parsing, `exp` expiration enforcement, simulated RBAC route matrix, and real Web Crypto `HMAC-SHA256` payload integrity verification. |
| **IoT Engineering** | IoT MQTT Topic Matcher & Alert Engine | `SIMULATION` | MQTT wildcard matching (`+` single-level, `#` multi-level), threshold rule evaluation, and simulated relay/webhook dispatch. |
| **Automation Engineering** | JSON Payload Optimizer | `LIVE EXECUTION` | Recursive `O(n)` AST cleanup removing `null`, `""`, and `[]` fields, minification, and real UTF-8 `Blob` byte-savings measurement. |

---

## 2. Portfolio System Architecture & Offline PWA Data Flow

```mermaid
flowchart LR
  Browser["User / Recruiter Browser"] --> SW["Service Worker (sw.js)"]
  SW -->|"Cache-First Static Assets"| Static["index.html, styles.css, avatar.jpg, CVs"]
  Static --> RV["Recruiter Quick View Modal (60s Summary)"]
  Static --> Labs["6 Interactive Labs (Zero Server Upload)"]
  Labs --> WebCrypto["Web Crypto API (HMAC-SHA256 / SHA-256)"]
  Labs --> Perf["performance.now() CPU Profiler"]
  Static -->|"Optional Admin-Locked BYOK"| Chat["Portfolio Q&A Assistant"]
```

### Webhook HMAC-SHA256 & MQTT Trigger Sequence (Reference Architecture)

```mermaid
sequenceDiagram
  participant Gateway as Payment Gateway (VNPay/Stripe)
  participant API as Backend API (Node.js/Laravel)
  participant DB as MySQL / SQL Server
  participant Broker as MQTT Broker
  participant Edge as ESP32 / Printer Node

  Gateway->>API: POST /webhook/payment (JSON + X-Webhook-Signature)
  API->>API: Compute HMAC-SHA256(rawBody, secret)
  alt Signature Mismatch
    API-->>Gateway: 401 Invalid Signature
  else Signature Valid
    API->>DB: BEGIN TRANSACTION -> Mark order PAID (idempotent)
    DB-->>API: COMMIT OK
    API->>Broker: Publish topic: print/zone-a/receipt (QoS 1)
    Broker-->>Edge: Deliver print job (buffered if offline)
    API-->>Gateway: 200 OK
  end
```

---

## 3. API & Rule Specifications (Demo Reference)

### A. JWT & RBAC Matrix Rules (Simulated)
- `GET /api/v1/orders` → Allowed roles: `admin`, `staff`
- `POST /api/v1/orders` → Allowed roles: `admin`, `staff`
- `DELETE /api/v1/users/:id` → Allowed roles: `admin`
- `PUT /api/v1/system/config` → Allowed roles: `admin`
- Expired `exp < now` tokens return `401 EXPIRED` regardless of role claim.

### B. MQTT Wildcard Matching Rules
- `+`: Matches exactly **one** topic hierarchy level (e.g. `factory/+/esp32/temp` matches `factory/zone-a/esp32/temp`).
- `#`: Matches **zero or more** trailing hierarchy levels (must appear as the last token).

---

## 4. Testing, Known Limitations & Future Improvements

- **Testing Guide:** Run `python tests/verify_portfolio.py` to verify all 180+ VI/EN i18n keys, zero hardcoded secrets, valid JSON-LD, valid local file references, PWA files, and interactive lab functions.
- **Known Limitations:**
  - Browser SQL Analyzer uses static regex/pattern heuristics rather than a full SQL parser or live MySQL `EXPLAIN` engine.
  - MQTT Simulator evaluates single-message matching locally without connecting to an external TCP/WebSocket MQTT broker.
- **Future Improvements:**
  - Add an interactive SQLite-WASM (`sql.js`) sandbox for real in-browser `EXPLAIN QUERY PLAN` execution.
