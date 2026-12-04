#!/usr/bin/env python3
"""Ergo watch: check Hugging Face for changes that would reopen adoption.

Looks for:
  1. A GGUF build of Ergo (llama.cpp path).
  2. Smaller variants (distilled / mini / lower-precision) that could fit
     Chromebook-class hardware.
  3. Any new Ergo model repos at all (worth a human look).

Stdlib only. Run:  python3 ergo_watch.py
Exit code is always 0; findings are printed as a short report.
"""

import json
import sys
import urllib.request

HF_SEARCH = "https://huggingface.co/api/models?search={q}&limit=100&full=false"
UA = {"User-Agent": "vision-ergo-watch/1.0"}


def fetch(query):
    url = HF_SEARCH.format(q=urllib.request.quote(query))
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    print("== Ergo watch ==")
    try:
        ergo = fetch("ergo")
    except Exception as e:
        print(f"Hugging Face unreachable: {e}")
        return

    names = [m.get("id", "") for m in ergo]
    ergo_like = [n for n in names if "ergo" in n.lower()]
    print(f"Models matching 'ergo': {len(ergo_like)}")
    for n in ergo_like[:20]:
        print(f"  - {n}")

    gguf = [n for n in ergo_like if "gguf" in n.lower()]
    if gguf:
        print("\n!! GGUF builds found — llama.cpp path may be open:")
        for n in gguf:
            print(f"  - {n}")
    else:
        print("\nNo GGUF builds found. llama.cpp path still closed.")

    small = [n for n in ergo_like
             if any(k in n.lower() for k in ("mini", "small", "distill", "lite", "nano"))]
    if small:
        print("\n!! Possible smaller variants — check sizes:")
        for n in small:
            print(f"  - {n}")
    else:
        print("No smaller variants found.")

    print("\nReminder: also check manually for a free access route "
          "(GitHub Models listing, free inference tier).")
    print("If anything above is new, re-run the adoption evaluation in README.md.")


if __name__ == "__main__":
    sys.exit(main())
