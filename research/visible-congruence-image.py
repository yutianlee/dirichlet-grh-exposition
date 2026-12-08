"""Compute the local image length in Theorem 3.2 over Z_(p).

Run with a JSON file or pass one JSON object as an argument:
  python visible-congruence-image.py '{"prime":5,"H":[[5]],"J":[[2]]}'

H is a square basis for the image of the invisible lattice in L/(L cap W).
The columns of J are the images there of T applied to a basis of L cap W.
Both matrices must refer to the same quotient basis. Entries may be integers
or exact fraction strings with denominators prime to p. This evaluates data
provided by the caller. It does not generate the automorphic lattices.
"""

import argparse
import json
from fractions import Fraction
from math import lcm
from pathlib import Path

from sympy import Matrix, isprime, zeros
from sympy.matrices.normalforms import hermite_normal_form


def matrix_over_local_integers(rows, p):
    if not isinstance(rows, list) or not all(isinstance(r, list) for r in rows):
        raise ValueError('each matrix must be a list of rows')
    if not rows:
        return zeros(0, 0)
    width = len(rows[0])
    if any(len(r) != width for r in rows):
        raise ValueError('matrix rows must have the same length')
    entries = []
    for row in rows:
        for x in row:
            if type(x) not in (int, str):
                raise ValueError('use an integer or an exact fraction string')
            a = Fraction(x)
            if a.denominator % p == 0:
                raise ValueError(f'{a} is not integral at {p}')
            entries.append(a)
    return Matrix(len(rows), width, entries)


def valuation_of_integer(n, p):
    if not n:
        raise ValueError('the invisible lattice must have full rank')
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def image_lengths(data):
    p = data['prime']
    if type(p) is not int or not isprime(p):
        raise ValueError('prime must be a rational prime')
    H = matrix_over_local_integers(data['H'], p)
    J = matrix_over_local_integers(data['J'], p)
    if H.rows != H.cols or J.rows != H.rows:
        raise ValueError('H must be square and J must have the same row count')
    if not H.rows:
        return {'quotient_rank': 0, 'map_rank': 0, 'gluing_length': 0, 'image_length': 0}
    joined = H.row_join(J)
    # Clear p-units before integer column Hermite reduction. Both lattice
    # indices have the same valuations after this change of coordinates.
    denominator = lcm(*(int(x.q) for x in joined))
    full = (denominator * joined).applyfunc(int)
    base = full[:, :H.cols]
    g = valuation_of_integer(int(base.det()), p)
    enlarged = hermite_normal_form(full)
    remaining = valuation_of_integer(int(enlarged.det()), p)
    return {'quotient_rank': H.rows, 'map_rank': J.rank(), 'gluing_length': g,
            'image_length': g - remaining}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', help='JSON file path or inline JSON object')
    value = parser.parse_args().input
    raw = value if value.lstrip().startswith('{') else Path(value).read_text()
    try:
        print(json.dumps(image_lengths(json.loads(raw)), indent=2))
    except (ValueError, KeyError, ZeroDivisionError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
