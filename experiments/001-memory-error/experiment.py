"""E-00 / 001. Enumerate every orbit once. Python 3.10+, standard library."""
from itertools import product
import json


def survey(n, d):
    seen = set()
    total = full = equal = longest = 0
    gap = -1
    witness = None
    for state in product(range(n), repeat=n + 2):
        if state in seen:
            continue
        p, x, *a = state
        path = []
        while (p, x, *a) not in seen:
            seen.add((p, x, *a))
            path.append(x)
            # Read the old destination before overwriting it.
            a[x], p, x = (p + d) % n, x, a[x]

        assert (p, x, *a) == state
        counts = [path.count(i) for i in range(n)]
        assert all(counts[i] == counts[i-d] for i in range(n))
        total += 1
        full += min(counts) > 0
        equal += len(set(counts)) == 1
        longest = max(longest, len(path))
        if d == 1:
            # Include gaps crossing the end of a cycle.
            last = {}
            for t, i in enumerate(path * 2):
                if i in last and t - last[i] - 1 > gap:
                    gap = t - last[i] - 1
                    witness = dict(initial=state, site=i, start=last[i],
                                   end=t, visits=counts)
                last[i] = t
    assert len(seen) == n ** (n + 2)
    return dict(n=n, shift=d, states=len(seen), cycles=total,
                all_sites=full, equal_visits=equal, longest=longest,
                max_absence=gap if d == 1 else None, witness=witness)


if __name__ == "__main__":
    cases = [(n, 1) for n in range(2, 6)] + [(6, d) for d in range(4)]
    print(json.dumps([survey(n, d) for n, d in cases], indent=2))
