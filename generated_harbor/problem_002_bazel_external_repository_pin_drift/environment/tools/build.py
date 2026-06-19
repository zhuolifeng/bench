#!/usr/bin/env python3
from pathlib import Path
import argparse


ROOT = Path(__file__).resolve().parents[1]


def read_pin() -> str:
    for line in (ROOT / "deps.lock").read_text().splitlines():
        if line.startswith("proto_rules="):
            return line.split("=", 1)[1].strip()
    raise SystemExit("missing proto_rules pin")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sandbox", action="store_true")
    args = parser.parse_args()
    pin = read_pin()
    if args.sandbox and pin != "1.2":
        raise SystemExit(f"sandbox requires proto_rules 1.2, got {pin}")

    out = ROOT / "generated"
    out.mkdir(exist_ok=True)
    suffix = "normalized" if pin == "1.2" else "legacy"
    (out / "user_pb.py").write_text(
        "SCHEMA_VERSION = '1.2'\n"
        f"NORMALIZATION_MODE = '{suffix}'\n"
        "FIELDS = ['id', 'email']\n"
    )


if __name__ == "__main__":
    main()
