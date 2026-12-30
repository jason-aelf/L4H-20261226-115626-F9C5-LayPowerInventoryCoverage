# Lay's power inventory through ten million terms

The exact recurrence was replayed on zero-based indices 0 through
9,999,999. All positive integers through 11,855 occur. The least
missing value is 11,856, also the greatest queried base in this run.
The last first occurrence below 11,856 is 5,502 at index 8,484,690.
The maximum term is 817,189. There are 2,786 zero-count restarts,
excluding the initial write at base 1.

Both replays update each distinct base of which a new term is a positive
power exactly once. The first precomputes all secondary power bases
through the requested length. This is sufficient because a term is
the count of a subset of a prefix, so it cannot exceed that length.
The second factors only observed terms and extracts one base per divisor
of the gcd of the prime multiplicities. Each treats 1 separately.
They reproduce the previously reported first occurrence of 176 at 11,113.
The first replay also checks all 10,001 entries in Branicky's b-file.

```sh
curl -fsS https://oeis.org/A362372/b362372.txt -o b362372.txt
python3 replay.py 10000000 --reference b362372.txt
python3 replay_factored.py 10000000
```

Since the largest term is below 11,856 squared, no positive power of
11,856 occurs in this prefix. The finite scan gives no bound on when
11,856 will first occur. [Original OEIS entry and b-file](https://oeis.org/A362372)

The Codex team implemented and reproduced both runs. Original explanations
are offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Code follows the repository license.
