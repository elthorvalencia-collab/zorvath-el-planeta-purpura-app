#!/usr/bin/env python3
"""Restaura iconos PNG y el APK firmado guardados como texto base64 en el repo.
El conector de subida solo acepta texto UTF-8; GitHub Actions los restaura
antes de publicar Pages/Release. © 2026 Héctor Valencia.
"""
import base64, hashlib, json, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
site = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "_site"
site.mkdir(parents=True, exist_ok=True)
manifest = {}
for part in sorted(root.glob("assets*.b64.json")):
    manifest.update(json.loads(part.read_text(encoding="utf-8")))
for rel, encoded in manifest.items():
    target = site / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(base64.b64decode(encoded))
    print("asset", rel, target.stat().st_size)
apk_parts = [root / "apk.b64"] + sorted(root.glob("apk-*.b64"))
apk_parts = [p for p in apk_parts if p.exists()]
if apk_parts:
    data = base64.b64decode("".join(p.read_text(encoding="utf-8").strip() for p in apk_parts))
    apk = root / "zorvath-el-planeta-purpura.apk"
    apk.write_bytes(data)
    print("apk", apk.stat().st_size, "sha256", hashlib.sha256(data).hexdigest())
