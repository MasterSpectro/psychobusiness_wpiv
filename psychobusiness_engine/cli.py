"""Command-line entry point for the V0.1 vertical slice."""
import argparse
import json
from .core import run_forecast


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the Psychobusiness Engine V0.1 CSV forecast demonstration")
    parser.add_argument("csv", help="Chronological CSV using the documented input schema")
    parser.add_argument("--output", default="engine_output", help="Output directory")
    parser.add_argument("--min-train", type=int, default=80)
    parser.add_argument("--step", type=int, default=1)
    parser.add_argument("--evidence-status", choices=("synthetic_software_test", "exploratory", "empirical"), default="synthetic_software_test")
    args = parser.parse_args()
    result = run_forecast(args.csv, args.output, min_train=args.min_train, step=args.step, evidence_status=args.evidence_status)
    print(json.dumps({"status": "completed", "output": args.output, "models": result["models"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
