from src.crypto_utils import *

private_key, public_key = generate_keys()

message = "PBFT Test"

signature = sign_message(private_key, message)

print(
    verify_signature(
        public_key,
        message,
        signature
    )
)