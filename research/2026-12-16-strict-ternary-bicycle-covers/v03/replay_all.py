"""Replay the archived finite checks; not a proof or distance-search certificate."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CASES = [
    ("verify_independent.py", "strict_verification_replay.json", 5),
    ("verify_generalized.py", "generalized_verification.json", 9),
]

def main():
    for script, reference, expected_count in CASES:
        result = subprocess.run(
            [sys.executable, "-E", "-B", str(ROOT / script)],
            cwd=ROOT, capture_output=True, text=True, check=True,
            timeout=300,
        )
        actual = json.loads(result.stdout)
        expected = json.loads((ROOT / reference).read_text(encoding="utf-8"))
        if actual != expected:
            raise SystemExit(f"{script}: recorded output mismatch")
        if len(actual["cases"]) != expected_count:
            raise SystemExit(f"{script}: unexpected case count")
        print(f"{script}: {expected_count} cases matched", flush=True)
    print("PASS: 14 finite cases; not certification of minimum distances or general proofs.")

if __name__ == "__main__":
    main()
