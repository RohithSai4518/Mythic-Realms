# Security & Sensitive Data Policy: Mythic Realms

## 1. Secrets & Credentials Isolation
- **No Hardcoded Credentials**: The repository contains zero API keys, passwords, authentication tokens, private certificates, or personally identifiable information (PII).
- **Environment Template**: All configurable parameters are isolated in `.env.example`.
- **Gitignore Protection**: `.gitignore` strictly ignores `.env`, `.env.local`, `*.pem`, `*.key`, `*.secret`, and user save game files (`saves/*.json`).

---

## 2. Save File Security & Checksum Verification
- **Cryptographic SHA-256 Checksums**: All persistent save game files are enveloped with a SHA-256 checksum calculated over canonical JSON payloads.
- **Corrupted File Detection**: If save files are truncated or tampered with, the checksum validation immediately detects the discrepancy and attempts recovery from automatic `.bak` backup files.
- **Safe Serialization**: Game saves use structured JSON serialization rather than unsafe Python `pickle` deserialization, mitigating arbitrary code execution vulnerabilities.

---

## 3. Path Traversal & File Boundary Controls
- Save files and log outputs are constrained to explicitly configured local project directories (`saves/`, `logs/`).
- File names are sanitized and checked against path traversal patterns (`..`, absolute paths).
