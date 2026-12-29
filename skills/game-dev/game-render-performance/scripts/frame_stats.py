"""Resume intervalos em milissegundos exportados pelo profiler. Python 3.10+."""
import argparse
import json
import math
from pathlib import Path


def summarize(samples, target=None):
    if target is not None and (not math.isfinite(target) or target <= 0):
        raise ValueError("a meta precisa ser positiva e finita")
    data = sorted(samples)
    if not data or any(not math.isfinite(v) or v <= 0 for v in data):
        raise ValueError("informe intervalos positivos e finitos em milissegundos")
    duration = math.fsum(data)
    n = len(data)
    result = {"frames": n, "duration_ms": duration, "frames_per_second": 1000 * n / duration,
              "worst_ms": data[-1], "short_sample_for_p99": n < 100}
    for percentile in (50, 95, 99):
        result[f"p{percentile}_ms"] = data[math.ceil(percentile * n / 100) - 1]
    if target is not None:
        budget = 1000 / target
        misses = sum(value > budget for value in data)
        result.update(budget_ms=budget, over_budget=misses, over_budget_percent=100 * misses / n)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--target", type=float, help="meta em FPS")
    args = parser.parse_args()
    try:
        with args.capture.open(encoding="utf-8-sig") as stream:
            report = summarize((float(line.strip()) for line in stream if line.strip()), args.target)
        print(json.dumps(report, indent=2, allow_nan=False))
    except (ValueError, OSError, OverflowError) as error:
        parser.error(str(error))
