import requests
import sys

try:
    resp = requests.get("http://localhost:8000/health", timeout=2)
    if resp.status_code == 200:
        sys.exit(0)
    else:
        sys.exit(1)
except Exception:
    sys.exit(1)