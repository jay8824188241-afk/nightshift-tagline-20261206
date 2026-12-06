#!/usr/bin/env python3
"""Nightshift Tagline Contest entry writer.

Tagline rationale: names the measured thing (real x402 payments),
states the concrete method (counted on-chain), carries the honesty
angle (corrections included), and ends on a repeatable phrase (no hype).
10 words, 80 characters — inside the <15-word and 1–100-char gates.
"""
import os

TAGLINE = "Nightshift: real x402 payments counted on-chain — corrections included, no hype."

def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    # Fall back to local output dir when /output is not writable (local testing)
    try:
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(TAGLINE)
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as f:
            f.write(TAGLINE)
        print(f"Wrote to fallback: {fallback}")
    print(TAGLINE)
    print(f"chars={len(TAGLINE)} words={len(TAGLINE.split())}")

if __name__ == "__main__":
    main()
