#!/usr/bin/env python3
"""Download identified public branding assets, for consortium review."""
from pathlib import Path
import json, urllib.request
root = Path(__file__).resolve().parents[1] / "assets" / "logos"
for item in json.loads((root / "sources.json").read_text()):
    p = root / item["file"]
    if p.exists():
        print("Already present:", p.name); continue
    try:
        req = urllib.request.Request(item["source"], headers={"User-Agent": "ASCENT website branding review/1.0 (Wageningen University)"})
        with urllib.request.urlopen(req, timeout=25) as r:
            data = r.read(5_000_001)
            if len(data)>5_000_000 or (not r.headers.get("Content-Type", "").startswith("image/") and not data.lstrip().startswith(b"<svg")):
                raise ValueError("Response is not a supported image")
        p.write_bytes(data); print("Saved:", p.name)
    except Exception as e:
        print("Not downloaded:", item["name"], e)
