# Lightweight Authentication Protocol using ASCON

Implementation of a lightweight authentication protocol based on ASCON authenticated encryption and hash functions.

Built as part of the **TP2 - Lightweight Cryptography** assignment at **ENSA Tangier** (GCYS2 - Cybersecurity & cyberintelligence).

---

## Protocol Overview

The protocol runs in 3 phases:

**Phase 1 - Registration**
- Client hashes the password locally using H(password)
- Server stores only H(password), never the plaintext password

**Phase 2 - Authentication**
- Client generates nonce Nc, server generates nonce Ns
- Client encrypts H(password) using ASCON-AEAD128 with nonce Nc||Ns
- Server decrypts, verifies the tag, and compares with stored hash

**Phase 3 - Benchmarks**
- Compares SHA-256, SHA3-256, and BLAKE2s performance
- Measures execution time over 10,000 iterations

---

## Security Properties

| Attack | Protection |
|---|---|
| Eavesdropping | ASCON encryption |
| Replay attack | Fresh nonces every session |
| Impersonation | Requires H(password) + shared key |
| Message tampering | ASCON authentication tag |
| Man-in-the-Middle | Tag verification fails |

---

## Project Structure
tp2-ascon-auth/
├── ascon.py        # ASCON library (NIST SP 800-232)
├── client.py       # Client-side logic
├── server.py       # Server-side logic
├── main.py         # Full protocol demo
├── benchmark.py    # Phase 3: hash function benchmarks
└── requirements.txt

---

## How to Run

**Full protocol demo:**
```bash
python main.py
```

**Hash function benchmarks:**
```bash
python benchmark.py
```

---

## Technologies

- Python 3
- ASCON-AEAD128 (NIST lightweight crypto standard)
- hashlib (SHA-256, SHA3-256, BLAKE2s)