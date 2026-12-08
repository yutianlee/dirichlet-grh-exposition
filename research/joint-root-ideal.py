#!/usr/bin/env python3
"""Compute the polynomial separation ideal for a matrix of integer joint spectra.

For Proposition 12.15, equation (124) of the selected-subspace note, the
positive generator d satisfies
    d Z = {f(0) : f in Z[T_1,...,T_k], f(a)=0 for each retained tuple a}.
The tested projection identity permits omitting any tuple with an exact zero
coordinate. Each single-place generator uses all distinct nonzero entries in
that coordinate of the original matrix, including entries in omitted tuples.

Example: python joint-root-ideal.py '[[2,1],[1,2]]'
Also accepts a JSON matrix on stdin or via --file PATH. Requires SymPy.
This tool covers integer input only. Its examples are synthetic.
"""

import argparse
import json
import sys
from math import prod
from pathlib import Path

from sympy import Matrix, ones
from sympy.matrices.normalforms import hermite_normal_form


def separation_generator(hard_rows, width):
    """Generate the lattice of evaluations at the origin and the retained points."""
    if not hard_rows:
        return 1
    points = [(0,) * width, *hard_rows]
    basis = ones(len(points), 1)  # evaluations of the constant polynomial 1
    while True:
        # Each round adds the coordinate multiples of every basis column.
        multiples = [
            Matrix(basis.rows, basis.cols,
                   lambda i, j: points[i][w] * basis[i, j])
            for w in range(width)
        ]
        enlarged = hermite_normal_form(Matrix.hstack(basis, *multiples))
        if enlarged == basis:
            break
        basis = enlarged

    # This ascending sequence of submodules of Z^s stabilizes. Its stable
    # lattice contains 1 and is closed under all coordinates, so consists
    # exactly of polynomial evaluations. Interpolation at distinct rational
    # points gives full rank. In the upper triangular column HNF, the last
    # s-1 rows force all but the first coefficient of an axis vector to vanish.
    if basis.shape != (len(points), len(points)) or not basis.is_upper:
        raise ArithmeticError("expected a full-rank upper triangular column HNF")
    return abs(int(basis[0, 0]))


def calculate(rows):
    if not isinstance(rows, list):
        raise ValueError("expected a JSON array of rows")
    width = None
    for row in rows:
        if not isinstance(row, list) or not row:
            raise ValueError("each row must be a nonempty JSON array")
        if any(type(value) is not int for value in row):
            raise ValueError("each coordinate must be an integer")
        if width is None:
            width = len(row)
        elif len(row) != width:
            raise ValueError("all rows must have the same number of coordinates")
    width = width or 0
    hard_rows = sorted({tuple(row) for row in rows if 0 not in row})
    single = [
        abs(prod({row[w] for row in rows if row[w] != 0}))
        for w in range(width)
    ]
    return {
        "coefficient_ring": "Z",
        "retained_tuples": [list(row) for row in hard_rows],
        "joint_generator": separation_generator(hard_rows, width),
        "single_place_generators": single,
    }


def self_test():
    cases = [
        ([[2, 1], [1, 2]], 1, [2, 2]),
        ([[2, 2], [4, 2]], 2, [8, 2]),
        ([[2, 2], [4, 4]], 8, [8, 8]),
        ([[0, 3], [5, 0], [2, 2], [4, 2], [2, 2]], 2, [40, 6]),
        ([[-3], [2], [-3], [0]], 6, [6]),
        ([[0, 7], [5, 0]], 1, [5, 7]),
        ([], 1, []),
    ]
    for rows, joint, single in cases:
        result = calculate(rows)
        assert result["joint_generator"] == joint, (rows, result)
        assert result["single_place_generators"] == single, (rows, result)
    print(f"{len(cases)} integer examples passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    inputs = parser.add_mutually_exclusive_group()
    inputs.add_argument("matrix", nargs="?", help="JSON matrix, e.g. '[[2,1],[1,2]]'")
    inputs.add_argument("--file", type=Path, help="read the JSON matrix from this file")
    inputs.add_argument("--self-test", action="store_true", help="check the worked examples")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    try:
        if args.file is not None:
            rows = json.loads(args.file.read_text(encoding="utf-8"))
        elif args.matrix is not None:
            rows = json.loads(args.matrix)
        else:
            rows = json.load(sys.stdin)
        result = calculate(rows)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
