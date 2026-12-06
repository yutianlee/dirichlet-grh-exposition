#!/usr/bin/env python3
"""Compute the rational local bound of Proposition 9.3 from JSON on stdin.

Keys: prime, gram, visible (zero-based indices), hecke_rows (one row per
system, one column per integral Hecke generator). Use integers or fraction
strings for exact input. The calculation enumerates the subsets of the mixed
classes. With --example, run the three-system example in Section 9 at p=5.
"""
import argparse
from fractions import Fraction
from itertools import combinations
import json
import sys

from sympy import Matrix, Rational, isprime


def valuation(value, prime):
    """Additive p-adic valuation of a nonzero rational number."""
    value = Fraction(value)
    if not value:
        raise ValueError("the valuation requires a nonzero number")
    numerator, denominator = abs(value.numerator), value.denominator
    exponent = 0
    while numerator % prime == 0:
        numerator //= prime
        exponent += 1
    while denominator % prime == 0:
        denominator //= prime
        exponent -= 1
    return exponent


def exact(value):
    if not isinstance(value, (str, int)) or isinstance(value, bool):
        raise ValueError("use an integer or a rational string")
    return Fraction(value)


def local_bound(data):
    prime = data["prime"]
    if not isinstance(prime, int) or not isprime(prime):
        raise ValueError("prime must be a positive prime integer")
    gram = Matrix([[Rational(exact(x)) for x in row] for row in data["gram"]])
    size = gram.rows
    if size == 0 or size != gram.cols or gram != gram.T or not gram.is_positive_definite:
        raise ValueError("gram must be a nonempty symmetric positive definite matrix")
    visible = set(data["visible"])
    indices = set(range(size))
    if not visible <= indices or any(type(i) is not int for i in visible):
        raise ValueError("visible indices must be integers in the Gram matrix")
    rows = [tuple(map(exact, row)) for row in data["hecke_rows"]]
    if len(rows) != size or len({len(row) for row in rows}) != 1 or len(set(rows)) != size:
        raise ValueError("provide one distinct Hecke row of the same width per system")
    factors = {}
    for i, row in enumerate(rows):
        if any(x.denominator % prime == 0 for x in row):
            raise ValueError("Hecke coefficients must be integral at the prime")
        residue = tuple(x.numerator * pow(x.denominator, -1, prime) % prime for x in row)
        factors.setdefault(residue, []).append(i)

    frozen = sorted(i for group in factors.values() if set(group) <= visible for i in group)
    mixed = [group for group in factors.values() if set(group) & visible and set(group) - visible]
    active = sorted(i for group in mixed for i in group)
    factor_of = {i: k for k, group in enumerate(mixed) for i in group}
    log_minor = {}
    for length in range(len(active) + 1):
        for subset in combinations(active, length):
            selection = frozen + list(subset)
            minor = gram.extract(selection, selection).det() if selection else 1
            log_minor[frozenset(subset)] = valuation(minor, prime)

    largest = [[0] * len(mixed) for _ in mixed]
    for subset, base_value in log_minor.items():
        for i, j in combinations(sorted(set(active) - subset), 2):
            delta = (log_minor[subset | {i, j}] + base_value
                     - log_minor[subset | {i}] - log_minor[subset | {j}])
            r, s = sorted((factor_of[i], factor_of[j]))
            largest[r][s] = max(largest[r][s], delta)

    a = [len(set(group) & visible) for group in mixed]
    omitted = [len(group) - count for group, count in zip(mixed, a)]
    curvature = sum((Fraction(largest[r][r] * a[r] * omitted[r], 2)
                     for r in range(len(mixed))), Fraction(0))
    pair_cost = 0
    for r, group in enumerate(mixed):
        for s in range(r + 1, len(mixed)):
            curvature += largest[r][s] * min(a[r] * omitted[s], a[s] * omitted[r])
        for i in set(group) & visible:
            for j in set(group) - visible:
                pair_cost += min(valuation(x - y, prime) for x, y in zip(rows[i], rows[j]) if x != y)

    return {"residual_classes": list(factors.values()), "frozen_visible": frozen,
            "mixed": mixed, "congruence_bound": pair_cost,
            "four_minor_bound": str(curvature),
            "combined_bound": str(min(curvature, pair_cost))}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--example", action="store_true")
    args = parser.parse_args()
    example = {"prime": 5, "gram": [[1, "1/2", "1/626"], ["1/2", 1, "1/2"],
                                    ["1/626", "1/2", 1]],
               "visible": [0, 1], "hecke_rows": [[1, 0], [0, 25], [0, 0]]}
    try:
        print(json.dumps(local_bound(example if args.example else json.load(sys.stdin)), indent=2))
    except (ValueError, TypeError, KeyError) as error:
        parser.exit(2, f"Invalid input: {error}\n")
