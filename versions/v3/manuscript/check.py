"""Finite checks of the modular recurrence and distribution. Run with Python 3."""
from collections import Counter

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def advance(row):
    x = 1
    result = []
    for _ in row:
        x = row[x]
        result.append(x)
    return result


def check(k):
    size = 2**k
    c = size - 3
    row = [(x + 1) % size for x in range(size + 9)]
    for _ in range(3):
        row = advance(row)
    expected = [min(2**(min(x, k) + 3) - 3, c) for x in range(len(row))]
    t = k - 3
    for depth in range(3, 11):
        assert row == expected
        assert row.index(c) == t and all(x == c for x in row[t:])
        counts = Counter(row[:size])
        assert counts[c] == size - t
        assert len(counts) == t + 1
        assert sum(abs(counts[x] - 1) for x in range(size)) == 2 * (size - t - 1)
        hits = Counter()
        longest = 0
        for x in range(size):
            y = x
            steps = 0
            while y != c:
                steps += 1
                assert steps <= t + 1
                y = row[y]
            hits[steps] += 1
            longest = max(longest, steps)
            assert y == c == row[c]
        y, steps = 0, 0
        while y < t:
            y = row[y]
            steps += 1
        assert longest == steps + 1
        assert hits[0] == 1
        h = c
        for j in range(1, longest + 1):
            # Invert one step at a time, using the independently capped row.
            h = next(i for i, value in enumerate(expected) if value >= h)
            assert sum(count for delay, count in hits.items() if delay > j) == h
        assert h == 0
        if depth == 10:
            break
        old = t
        t, x = 0, 1
        while x < old:
            x = expected[x]
            t += 1
        assert t <= max(0, old - 1)
        row = advance(row)
        expected = advance(expected)
    return 8 * (size + 9)


total = sum(check(k) for k in range(3, 17))
print(f"All {total} values agree for 3 <= k <= 16, 3 <= m <= 10, 0 <= n <= 2^k + 8.")
print("Thresholds, total variation and first hitting time distributions agree on every representative set.")


def check_images(n):
    q, a = n, 0
    while q % 2 == 0:
        q //= 2
        a += 1
    order = 1
    while pow(2, order, q) != 1 % q:
        order += 1
    row = [(x + 1) % n for x in range(n)]
    for _ in range(3):
        row = advance(row)
    assert len(set(row)) == max(0, a - 3) + order
    for depth in range(3, 11):
        image = set(row)
        freq = Counter(row)
        assert sum(abs(freq[x] - 1) for x in range(n)) == 2 * (n - len(image))
        nxt = advance(row)
        assert set(nxt) <= image
        visited = set()
        for x in range(n):
            path = {}
            while x not in path and x not in visited:
                path[x] = len(path)
                x = row[x]
            if x in path:
                assert len(path) - path[x] <= len(image)
            visited.update(path)
        row = nxt


for n in range(2, 513):
    check_images(n)
print("Image sizes, inclusion, variation and cycle bounds agree for 2 <= N <= 512, 3 <= m <= 10.")

