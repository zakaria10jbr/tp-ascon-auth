import os
from ascon import ascon_decrypt
import hashlib

# Simulated database
database = {}   # { user_id: H(password) }
keys = {}       # { user_id: shared_key }

def register(user_id, hashed_password, key):
    if user_id in database:
        print("[SERVER] User already exists.")
        return False
    
    database[user_id] = hashed_password
    keys[user_id] = key
    print(f"[SERVER] User '{user_id}' registered successfully.")
    return True

def generate_nonce():
    ns = os.urandom(16)
    print(f"[SERVER] Generated Ns = {ns.hex()}")
    return ns

def verify(user_id, nc, ns, ciphertext, tag):
    if user_id not in database:
        print(f"[SERVER] Unknown user '{user_id}'.")
        return False

    # Step 1 - rebuild the nonce
    nonce = hashlib.sha256(nc + ns).digest()[:16]

    # Step 2 & 3 - decrypt and verify tag
    plaintext = ascon_decrypt(
        key            = keys[user_id],
        nonce          = nonce,
        associateddata = user_id.encode(),
        ciphertext     = ciphertext + tag,
        variant        = "Ascon-AEAD128"
    )

    # If tag is invalid, ascon_decrypt returns None
    if plaintext is None:
        print("[SERVER] Auth FAILED: message tampered or tag invalid.")
        return False

    # Step 4 - compare with stored hash
    if plaintext == database[user_id]:
        print("[SERVER] Auth SUCCESS ✔")
        return True
    else:
        print("[SERVER] Auth FAILED: wrong password.")
        return False