#!/usr/bin/env python3
"""Simple open-source CLI utility for MLH Global Hack Week Open Source Week."""
import math
import sys


def summarize(values):
    if not values:
        return {"count": 0, "mean": 0.0, "min": 0.0, "max": 0.0}
    total = math.fsum(values)
    return {
        "count": len(values),
        "mean": total / len(values),
        "min": min(values),
        "max": max(values),
    }


if __name__ == "__main__":
    nums = [float(x) for x in sys.argv[1:]] or [10.0, 20.0, 30.0]
    print(summarize(nums))
