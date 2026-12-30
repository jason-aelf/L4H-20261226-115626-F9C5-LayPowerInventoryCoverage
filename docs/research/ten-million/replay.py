"""Exact A362372 replay with an optional check against the OEIS b-file."""
import argparse
from collections import defaultdict
from math import isqrt
from pathlib import Path


def inventory(length):
    extra_bases = defaultdict(list)
    for base in range(2, isqrt(length) + 1):
        power = base * base
        while power <= length:
            extra_bases[power].append(base)
            power *= base

    counts = [0] * (length + 2)
    first = [-1] * (length + 1)
    counts[1] = 1
    first[1] = 0
    history = [1]
    base = 1
    restarts = 0
    peak_base = 1
    for index in range(1, length):
        count = counts[base]
        if count == 0:
            count = counts[1]
            base = 2
            restarts += 1
        else:
            base += 1
        peak_base = max(peak_base, base)
        if first[count] < 0:
            first[count] = index
        counts[count] += 1
        for extra in extra_bases.get(count, ()):
            counts[extra] += 1
        history.append(count)
    return history, first, restarts, peak_base


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("length", type=int)
    parser.add_argument("--reference", type=Path)
    args = parser.parse_args()
    if args.length < 2:
        parser.error("length must be at least two")
    history, first, restarts, peak_base = inventory(args.length)
    if args.reference:
        rows = [(int(row.split()[0]), int(row.split()[1]))
                for row in args.reference.read_text().splitlines()
                if row.strip() and not row.startswith("#")]
        for index, value in rows:
            assert history[index] == value, (index, history[index], value)
        print("reference_rows_verified", len(rows))
    missing = first.index(-1, 1)
    print("length", args.length, "least_missing", missing,
          "first_176", first[176] if args.length >= 176 else None,
          "restarts", restarts, "peak_base", peak_base)
    largest_index = max(first[:missing])
    print("last_new_index_below_least_missing", largest_index,
          "term", history[largest_index])


if __name__ == "__main__":
    main()
