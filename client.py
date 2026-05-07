import os
import hashlib
from tabnanny import verbose
from ascon import ascon_encrypt

def hash_password(password, hash_fn=hashlib.sha256, verbose=True):
    hp = hash_fn(password.encode()).digest()
    if verbose:
        print(f"[CLIENT] H(password) = {hp.hex()}")
    return hp

def generate_nonce():
    nc = os.urandom(16)
    print(f"[CLIENT] Generated Nc = {nc.hex()}")
    return nc

def encrypt(user_id, password, key, nc, ns, hash_fn=hashlib.sha256):
    # Step 1 - hash the password
    hp = hash_password(password, hash_fn)
    
    # Step 2 - rebuild the nonce
    nonce = hashlib.sha256(nc + ns).digest()[:16]
    
    # Step 3 - encrypt with ASCON
    raw = ascon_encrypt(
        key            = key,
        nonce          = nonce,
        associateddata = user_id.encode(),
        plaintext      = hp,
        variant        = "Ascon-AEAD128"
    )
    
    # Step 4 - split ciphertext and tag
    ciphertext = raw[:-16]
    tag        = raw[-16:]
    
    print(f"[CLIENT] Tag = {tag.hex()}")
    return ciphertext, tag

