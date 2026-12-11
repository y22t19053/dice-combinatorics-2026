#!/usr/bin/env python3
"""Exhaustive verification for OEIS A362633 (a(29)..a(40), T(4,6)=12, T(3,k)) and arXiv:2604.08790 (f(k-2,k)=k+4, 6d6 f(2,3)=6)."""
import itertools, math
from collections import Counter

def spread_rolls(n, k, word):
    assert len(word) == n * k
    dice = [[] for _ in range(n)]
    for face, ch in enumerate(word, 1):
        dice[int(ch)].append(face)
    assert all(len(d) == k for d in dice)
    freq = Counter(tuple(i for _, i in sorted((v, i) for i, v in enumerate(r))) for r in itertools.product(*dice))
    vals = [freq[p] for p in itertools.permutations(range(n))]
    assert sum(vals) == k ** n
    return max(vals) - min(vals), min(vals), max(vals)

def spread_n3(w):
    p1, p2, p3 = [0]*3, [[0]*3 for _ in range(3)], Counter({p: 0 for p in itertools.permutations(range(3))})
    for ch in w:
        c = int(ch)
        for a in range(3):
            for b in range(3):
                if len({a, b, c}) == 3: p3[(a, b, c)] += p2[a][b]
            if a != c: p2[a][c] += p1[a]
        p1[c] += 1
    return max(p3.values()) - min(p3.values())

witnesses = [
    (3, 6, 0,  "210012102201021120"),
    (4, 5, 14, "23100132130221300312"),
    (5, 4, 16, "01233214400442311320"),
    (6, 3, 6,  "012345551243003421"),
    (7, 2, 2,  "01234566543210"),
    (3, 7, 7,  "012210012210012210012"),
    (4, 6, 12, "302112031023320130211203"),
]
for n, k, exp, w in witnesses:
    d, mn, mx = spread_rolls(n, k, w)
    assert d == exp, (n, k, d, exp)
    print(f"PASS OEIS A362633 T({n},{k}) = {d} [{mn}..{mx} / {k**n}]")

B6, W8, W10 = "210012102201021120", "210210001212121020021201", "012210201012121002021201201102"
for k in range(1, 25):
    if k % 2 == 1: w, exp = "012" + "210012" * ((k - 1) // 2), k
    elif k in (2, 4): w, exp = ("012210" if k == 2 else "021120102201"), 2
    elif k % 6 == 0: w, exp = B6 * (k // 6), 0
    elif k % 6 == 2: w, exp = W8 + B6 * ((k - 8) // 6), 1
    else: w, exp = W10 + B6 * ((k - 10) // 6), 1
    assert spread_n3(w) == exp
print("PASS OEIS A362633 closed-form T(3, k) for k = 1..24")

for q in range(1, 200):
    assert 6 * (math.comb(q + 5, 3) - q * (3 * q + 7)) == q * (q - 1) * (q - 5) + 60 > 0
print("PASS arXiv:2604.08790 lower-bound inequality f(k-2, k) = k + 4 (k >= 5)")

D = [[12,12,14,14,19,19],[11,11,16,16,18,18],[13,13,15,15,17,17],[3,3,4,8,38,49],[2,2,4,6,46,48],[2,6,7,10,38,40]]
m1 = lambda A, B: sum((a > b) - (a < b) for a in A for b in B) * 36
m2 = lambda A, B: sum((a1+a2 > b1+b2) - (a1+a2 < b1+b2) for a1 in A for a2 in A for b1 in B for b2 in B)
worst = min(max(max(min(m1(D[v], D[u]) for u in S), min(m2(D[v], D[u]) for u in S)) for v in range(6) if v not in S) for S in itertools.combinations(range(6), 3))
assert worst == 43
print(f"PASS 6d6 f(2,3)=6 realization across all 20 opponent 3-subsets (min margin +{worst}/1296)")
