"""Independent A362372 replay using prime exponents of observed values."""
from collections import Counter
from functools import cache
from math import gcd
from sys import argv


@cache
def bases(value):
    if value == 1:
        return [1]
    residue = value
    factors = {}
    divisor = 2
    while divisor * divisor <= residue:
        while residue % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            residue //= divisor
        divisor += 1
    if residue > 1:
        factors[residue] = 1
    exponent = gcd(*factors.values())
    roots = []
    for degree in range(1, exponent + 1):
        if exponent % degree == 0:
            root = 1
            for prime, multiplicity in factors.items():
                root *= prime ** (multiplicity // degree)
            roots.append(root)
    return roots


length = int(argv[1])
counts = Counter({1: 1})
first = {1: 0}
query = 1
restarts = 0
peak_query = 1
for index in range(1, length):
    term = counts[query]
    if term:
        query += 1
    else:
        term = counts[1]
        query = 2
        restarts += 1
    peak_query = max(peak_query, query)
    first.setdefault(term, index)
    for root in bases(term):
        counts[root] += 1
missing = next(k for k in range(1, length + 1) if k not in first)
last = max(range(1, missing), key=first.__getitem__)
print(length, missing, first[176], restarts, peak_query, first[last], last, max(first))
