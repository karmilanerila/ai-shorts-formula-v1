"""Best AI Shorts Formula entry writer.

Writes the 275-character formula to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output). Deterministic, stdlib only:
the same bytes on every run.
"""
import os

ENTRY = (
    "H0-2s: alarm 06:00, balance up. 'I slept. My AI farmed.' "
    "Loop: did it win? C: word-by-word, Archivo Bold, bottom; "
    "yellow=times+balance (proof). R: 02:00 stake,03:30 rebalance,"
    "05:00 claim, re-hook 'then-'; 24s fail; 28s balance now, "
    "Q=next hook. T:GPT-4o,ElevenLabs .7,CapCut."
)


def main():
    text = ENTRY
    if not 1 <= len(text) <= 280 or not text.strip():
        raise SystemExit("entry out of gate: %d chars" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
