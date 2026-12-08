"""Sign reviewed preview JSON. Key file must remain outside all repositories."""
import argparse
import base64
import json
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

parser = argparse.ArgumentParser()
parser.add_argument('template', type=Path)
parser.add_argument('key', type=Path)
parser.add_argument('output', type=Path)
args = parser.parse_args()
payload = json.dumps(json.loads(args.template.read_text()), sort_keys=True, separators=(',', ':')).encode()
key = Ed25519PrivateKey.from_private_bytes(args.key.read_bytes())
args.output.write_text(json.dumps({'payload': base64.b64encode(payload).decode(),
                                  'signature': base64.b64encode(key.sign(payload)).decode()}) + '\n')
