import server
import client

if __name__ == "__main__":
    # ─── Setup ───────────────────────────────────
    USER_ID  = "zakariae"
    PASSWORD = "mypassword123"
    KEY      = b"0123456789abcdef"

    # ─── Phase 1: Registration ───────────────────
    print("\n========== PHASE 1: REGISTRATION ==========")
    hp = client.hash_password(PASSWORD)
    server.register(USER_ID, hp, KEY)

    # ─── Phase 2: Authentication ─────────────────
    print("\n========== PHASE 2: AUTHENTICATION ==========")
    nc = client.generate_nonce()
    ns = server.generate_nonce()
    ciphertext, tag = client.encrypt(USER_ID, PASSWORD, KEY, nc, ns)
    result = server.verify(USER_ID, nc, ns, ciphertext, tag)

    if result:
        print("\n[MAIN] ✔ Authentication successful. Secure session established.")
    else:
        print("\n[MAIN] ✘ Authentication failed.")
        
        