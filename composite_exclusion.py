"""Exact trial division expressed through H(d, n; -1) = d*(n-2).

Author: shaimaa said soltan. Written and reviewed by GPT.
Run: python composite_exclusion.py 11 25 35 49
Uses integer arithmetic only; no complex-power approximation decides primality.
"""

import argparse
import json
from math import isqrt


def h_at_threshold(coefficient: int, n: int) -> int:
    """Evaluate the paper's fixed-coefficient sum at r=1 exactly."""
    if type(coefficient) is not int or type(n) is not int:
        raise TypeError("coefficient and n must be integers")
    if n < 2:
        raise ValueError("the sum requires n >= 2")
    return coefficient * (n - 2)


def smallest_divisor(t: int) -> int | None:
    """Return the smallest proper divisor, or None for primes and t < 2."""
    if type(t) is not int:
        raise TypeError("T must be an integer")
    if t < 4:
        return None
    for d in (2, 3):
        if t % d == 0:
            return d
    limit = isqrt(t)
    d = 5
    while d <= limit:
        if t % d == 0:
            return d
        if d + 2 <= limit and t % (d + 2) == 0:
            return d + 2
        d += 6
    return None


def classify(t: int) -> dict:
    """Classify T and, if composite, supply its exact H-factor witness."""
    d = smallest_divisor(t)
    result = {"T": t, "status": "neither prime nor composite"}
    if t < 2:
        return result
    if d is None:
        result["status"] = "prime"
    else:
        n = t // d + 2
        result.update(status="composite", divisor=d, cofactor=t // d,
                      sum_index=n, H=h_at_threshold(d, n))
    if t % 2:
        ell = (t - 1) // 2
        result.update(ell=ell, ell_mod_6=ell % 6,
                      angle_numerator_mod_12=t % 12)
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("T", nargs="+", type=int, help="integers to classify")
    args = parser.parse_args()
    print(json.dumps([classify(t) for t in args.T], indent=2))


if __name__ == "__main__":
    main()
