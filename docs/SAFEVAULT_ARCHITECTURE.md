# SafeVault — Offline-First Encrypted Password Manager (Technical Documentation)

> **Project Type:** Independent Personal Mobile Application (Zero-Cloud)  
> **Platform & Stack:** Flutter, Dart, Riverpod, GoRouter (`StatefulShellRoute`), Drift (SQLite), `AES-256-GCM`, `Argon2id`, `local_auth` (Android Keystore / iOS Keychain), `fl_chart`  
> **Android APK Release:** [Download SafeVault APK](https://drive.google.com/uc?export=download&id=1uzp6S8bmiWwCOBTlz0uot1TRg6oWT4Dc)

---

## 1. Project Overview & Problem Statement

Many password managers rely on cloud servers, creating subscription lock-in and remote attack surfaces, while naive local apps often store secrets in plaintext SQLite or derive encryption keys directly from weak passwords without a recovery path.

**SafeVault** solves this by providing an **offline-first (zero-cloud)** mobile vault with:
- Layered key hierarchy (`Argon2id` KEK wrapping a `256-bit DEK`).
- Independent **120-bit Recovery Key** for Master Password reset without losing vault data.
- Zero-cloud **encrypted local backup & restore** for safe migration when changing or losing a device.
- Device-level protections: biometric unlock backed by OS Keystore/Keychain, clipboard auto-clear, screen-capture protection, and an interactive Security Dashboard (`fl_chart`).

---

## 2. System Architecture & Data Flow

```mermaid
flowchart TB
  UI["Flutter UI (Dark/Light + fl_chart Security Dashboard)"] --> Router["GoRouter (StatefulShellRoute + Auth Guard)"]
  Router --> State["Riverpod Providers (VaultSession, AuthController, VaultRepo)"]
  State --> Auth{"Unlock Method"}
  Auth -->|"Master Password"| KDF["Argon2id KDF -> KEK"]
  Auth -->|"Biometrics"| Bio["local_auth + Keystore/Keychain"]
  Auth -->|"Forgotten Password"| Rec["120-bit Recovery Key -> Backup KEK"]
  KDF -->|"Unwrap"| DEK["256-bit DEK (In-Memory Only)"]
  Bio -->|"Unwrap"| DEK
  Rec -->|"Unwrap"| DEK
  DEK --> Crypto["AES-256-GCM Engine (Unique 96-bit Nonce + 128-bit MAC)"]
  Crypto --> DB["Drift / SQLite Local Database (Ciphertext Only)"]
  Crypto --> Backup["Encrypted Local Backup Archive (.svbak)"]
```

### Unlock & Decryption Sequence

```mermaid
sequenceDiagram
  actor User
  participant UI as Flutter UI / Riverpod
  participant Bio as local_auth / Keystore
  participant KDF as Argon2id KDF
  participant Crypto as AES-256-GCM
  participant DB as Drift (SQLite)

  User->>UI: Enter Master Password (or trigger Biometrics)
  alt Master Password
    UI->>KDF: Derive KEK(password, salt, memory/iterations)
    KDF-->>UI: 256-bit KEK
  else Biometric Unlock
    UI->>Bio: Authenticate & read sealed session key
    Bio-->>UI: Session Unwrapping Key
  end
  UI->>Crypto: Unwrap wrapped_dek with KEK (check GCM MAC)
  alt Invalid Key / Tampered
    Crypto-->>UI: MAC Verification Failed -> Reject & Lock
  else Valid
    Crypto-->>UI: 256-bit DEK held in memory only
    UI->>DB: Fetch encrypted vault_items rows
    DB-->>UI: (ciphertext, nonce, mac)
    UI->>Crypto: Decrypt rows with DEK
    Crypto-->>User: Display decrypted credentials
  end
```

---

## 3. Local Database Schema (Drift / SQLite)

```sql
CREATE TABLE vault_metadata (
  id INTEGER PRIMARY KEY CHECK (id = 1),
  kdf_salt BLOB NOT NULL,
  kdf_params TEXT NOT NULL,            -- Argon2id memory, parallelism, iterations
  wrapped_dek_master BLOB NOT NULL,    -- DEK encrypted by Argon2id KEK (cipher+nonce+mac)
  wrapped_dek_recovery BLOB NOT NULL,  -- DEK independently wrapped by 120-bit Recovery Key
  created_at INTEGER NOT NULL,
  updated_at INTEGER NOT NULL
);

CREATE TABLE vault_items (
  id TEXT PRIMARY KEY,                 -- UUID v4
  category TEXT NOT NULL,
  title_enc BLOB NOT NULL,             -- AES-256-GCM ciphertext
  username_enc BLOB NOT NULL,          -- AES-256-GCM ciphertext
  password_enc BLOB NOT NULL,          -- AES-256-GCM ciphertext
  notes_enc BLOB,                      -- Optional AES-256-GCM ciphertext
  nonce BLOB NOT NULL,                 -- Unique 96-bit nonce per record/update
  mac BLOB NOT NULL,                   -- 128-bit GCM authentication tag
  password_strength INTEGER NOT NULL,  -- Non-secret score for Security Dashboard
  updated_at INTEGER NOT NULL
);
```

---

## 4. Security Considerations & Lost-Device Handling

- **Zero Plaintext DEK Storage:** The 256-bit Data Encryption Key (DEK) exists unencrypted **only in volatile memory** during an unlocked session and is cleared on lock/background timeout.
- **Unique Nonce per Write:** Every `AES-256-GCM` encryption generates a fresh 96-bit CSPRNG nonce to prevent nonce-reuse attacks.
- **Tamper Detection:** Modifying any byte of ciphertext, nonce, or wrapped DEK causes `AES-256-GCM` MAC verification to fail before plaintext is exposed.
- **Lost-Device & Recovery Workflow:**
  - *Forgotten Master Password:* User enters their **120-bit Recovery Key** to unwrap `wrapped_dek_recovery`, set a new Master Password, and re-wrap `wrapped_dek_master` without re-encrypting or losing any vault rows.
  - *Lost/Replaced Device:* User imports their previously exported encrypted local backup file onto a clean device and unlocks it using either the Master Password or Recovery Key.
- **Side-Channel Mitigations:** Clipboard auto-clear timer after copying secrets and OS screen-capture/task-switcher blur protection (`FLAG_SECURE` on Android).

---

## 5. Installation, Usage & Testing Guide

### Installation (Android APK)
1. Download the APK from the release link above.
2. Enable *Install unknown apps* for your browser/file manager on Android and install `SafeVault`.
3. Launch the app offline — no network permission or account sign-up is required.

### Usage Guide
1. **Onboarding:** Create a strong Master Password and securely write down the generated **120-bit Recovery Key**.
2. **Manage Entries:** Add, search, and categorize credentials; view password health metrics on the **Security Dashboard**.
3. **Backup Regularly:** Export an encrypted local backup file and store it on external/offline media for device-loss resilience.

### Security & Functional Test Scenarios
| Test Case | Expected Behavior |
|---|---|
| Wrong Master Password | Argon2id KEK fails to unwrap `wrapped_dek_master` (GCM MAC mismatch); access denied. |
| Wrong 120-bit Recovery Key | Recovery unwrap rejected; vault state unchanged. |
| SQLite Ciphertext Tampering | Record decryption fails MAC authentication check and raises integrity error. |
| Biometric Cancel / Fallback | Falls back cleanly to Master Password without bypassing lock state. |
| Clean-Install Backup Restore | Importing encrypted backup on a fresh install restores all entries after Master Password or Recovery Key verification. |

---

## 6. Known Limitations & Future Improvements

- **Known Limitations:** Because SafeVault is strictly zero-cloud, losing *both* the Master Password and the 120-bit Recovery Key (or losing the device without an exported backup) makes data unrecoverable by design.
- **Future Improvements:** TOTP (2FA) authenticator code storage, optional local-Wi-Fi encrypted peer sync, and automated Flutter integration test runs in CI.
