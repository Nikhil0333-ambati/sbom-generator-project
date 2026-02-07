from app.sbom_generator import generate_sbom
from app.signer import sign_file
from app.verifier import verify_signature
import os

os.makedirs("output", exist_ok=True)

SBOM_FILE = "output/sbom.json"
SIGN_FILE = "output/sbom.sig"

PRIVATE_KEY = "keys/private_key.pem"
PUBLIC_KEY = "keys/public_key.pem"

generate_sbom(SBOM_FILE)
sign_file(SBOM_FILE, PRIVATE_KEY, SIGN_FILE)
verify_signature(SBOM_FILE, PUBLIC_KEY, SIGN_FILE)
