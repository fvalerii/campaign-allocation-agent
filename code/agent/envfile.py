"""Load KEY=VALUE pairs from an untracked .env file without overriding the environment.

Values are never printed or logged.
"""
import os
from pathlib import Path


def load_dotenv(*candidates):
    for c in candidates:
        p = Path(c)
        if not p.is_file():
            continue
        for line in p.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            if line.startswith("export "):
                line = line[len("export "):].strip()
            k, v = line.split("=", 1)
            k = k.strip()
            v = v.strip().strip('"').strip("'")
            if k and k not in os.environ:
                os.environ[k] = v
        return str(p)
    return None
