#!/usr/bin/env python3
"""Validate Telegraph eval-pool JSONL rows against documented limits."""
import json, sys, unicodedata, pathlib

def norm(s): return " ".join(unicodedata.normalize("NFC", s).split())
def validate(path):
    errors, prompts = [], set()
    lines = pathlib.Path(path).read_text(encoding="utf-8").splitlines()
    for i, line in enumerate(lines, 1):
        if len(line.encode()) > 65536: errors.append(f"row {i}: over 64KiB")
        try: r = json.loads(line)
        except Exception as e: errors.append(f"row {i}: invalid JSON {e}"); continue
        for f in ("prompt", "truth", "chosen", "rejected"):
            v = r.get(f, "")
            if not isinstance(v, str) or not norm(v): errors.append(f"row {i}: empty {f}")
        if not (16 <= len(norm(r.get("prompt",""))) <= 16000): errors.append(f"row {i}: prompt length")
        for f in ("truth", "chosen", "rejected"):
            if not (8 <= len(norm(r.get(f,""))) <= 32000): errors.append(f"row {i}: {f} length")
        if norm(r.get("chosen","")) == norm(r.get("rejected","")): errors.append(f"row {i}: chosen==rejected")
        if norm(r.get("truth","")) == norm(r.get("rejected","")): errors.append(f"row {i}: truth==rejected")
        p = norm(r.get("prompt","")).lower()
        if p in prompts: errors.append(f"row {i}: duplicate prompt")
        prompts.add(p)
        if r.get("label_kind") != "preference_pair": errors.append(f"row {i}: label_kind")
    return len(lines), errors

if __name__ == "__main__":
    bad = 0
    for p in sys.argv[1:]:
        n, errs = validate(p)
        print(f"{p}: {n} rows, {len(errs)} errors")
        for e in errs: print(" ", e)
        bad += len(errs)
    raise SystemExit(1 if bad else 0)
