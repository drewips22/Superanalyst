import argparse
import csv
import json
from pathlib import Path

from .model import audit, forecast, grade


def main():
    parser = argparse.ArgumentParser(description="Superanalyst poly")
    parser.add_argument("mode", choices=["forecast", "grade", "audit"])
    parser.add_argument("input", type=Path)
    parser.add_argument("--results", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if (args.mode == "grade") != bool(args.results):
        parser.error("--results hanya dan wajib untuk grade")
    with args.input.open(encoding="utf-8-sig", newline="") as f:
        if args.mode == "audit":
            report = audit(csv.DictReader(f))
        elif args.mode == "grade":
            report = grade(json.load(f), json.loads(args.results.read_text(encoding="utf-8")))
        else:
            report = forecast(json.load(f))
    data = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
    if args.out:
        with args.out.open("x", encoding="utf-8") as f:
            print(data, file=f)
    else:
        print(data)


if __name__ == "__main__":
    main()
