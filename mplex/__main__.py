import argparse
import json
from pathlib import Path
from datetime import datetime, timezone
from .runner import execute
from .report import save_reports

def main():
    parser = argparse.ArgumentParser(description="MPLS-X service-provider lab test runner")
    parser.add_argument("--config", required=True)
    parser.add_argument("--out", default="reports")
    args = parser.parse_args()
    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    results = execute(config)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    jp, mp = save_reports(results, Path(args.out), f"mplex_{stamp}")
    passed = sum(x["status"] == "PASS" for x in results)
    failed = len(results) - passed
    print(f"MPLS-X: {passed} passed, {failed} failed")
    print(f"JSON: {jp}")
    print(f"Markdown: {mp}")
    raise SystemExit(0 if failed == 0 else 1)

if __name__ == "__main__":
    main()
