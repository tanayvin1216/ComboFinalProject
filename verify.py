"""Check every claim in FINDINGS.md against exhaustive game-tree search."""
from itertools import combinations_with_replacement as cwr
from math import isqrt

import eatcakes as ec
import nonrepeating_nim as nn
import top_entails as te
from core import nim_sum

results = []


def check(name, ok):
    results.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")


def positions(max_size, heaps):
    for k in range(1, heaps + 1):
        yield from cwr(range(1, max_size + 1), k)


# ---------------------------------------------------------------- Top Entails
g = te.stack_values(3000)
check("TE: first values are 0 L 0 L 1 0 2 1 3 0 1 3 4 (Winning Ways)",
      g[:13] == [0, "L", 0, "L", 1, 0, 2, 1, 3, 0, 1, 3, 4])
check("TE: loony stacks up to 3000 are exactly 1, 3, 2403, 2505",
      [n for n in range(3001) if g[n] == "L"] == [1, 3, 2403, 2505])
check("TE normal: loony-or-nim-sum rule, all positions of <=3 stacks up to 11",
      all(te.solver.wins(te.start(*p)) == te.predict_normal(p, g) for p in positions(11, 3)))
check("TE normal: entailed stack n next to a loony stack is won iff n is odd",
      all(te.solver.wins((tuple(sorted((n, L, x))), n)) == (n % 2 == 1)
          for n in range(1, 10) for L in (1, 3) for x in range(1, 8)))
check("TE misere: mover loses iff all stacks are odd, <=3 stacks up to 11",
      all(te.solver.wins(te.start(*p), True) == te.predict_misere(p) for p in positions(11, 3)))
check("TE misere: entailed on an even stack wins, on an odd stack loses",
      all(te.solver.wins((tuple(sorted((n, x, y))), n), True) == (n % 2 == 0)
          for n in range(1, 10) for x in range(1, 8) for y in range(1, 8)))

# ------------------------------------------------------------------- Eatcakes
small = [(m, n) for m in range(1, 5) for n in range(m, 5)]
for misere in (False, True):
    name = "misere" if misere else "normal"
    ok = all(ec.free.wins(ec.start(*p), misere) == ec.predict(p, misere)
             for k in (1, 2) for p in cwr(small, k))
    ok = ok and all(ec.free.wins(ec.start(*p), misere) == ec.predict(p, misere)
                    for p in cwr(small[:7], 3))
    check(f"EC {name}: max-suspense parity rule matches search (1-3 cakes up to 4x4)", ok)
R = range(1, 200)
check("EC normal: 1xn is always a win", all(ec.suspense(1, n) == 1 for n in R))
check("EC normal: 2xn loses iff n = 2 mod 4",
      all((ec.suspense(2, n) % 2 == 0) == (n % 4 == 2) for n in R))
check("EC normal: 3xn loses iff n >= 3 and n = 0 or 3 mod 8",
      all((ec.suspense(3, n) % 2 == 0) == (n >= 3 and n % 8 in (0, 3)) for n in R))
check("EC normal (observed): 4xn loses iff n = 4 mod 8; 5xn iff n = 5 mod 8",
      all((ec.suspense(m, n) % 2 == 0) == (n % 8 == m) for m in (4, 5) for n in R))
check("EC misere: 1xn loses iff n = 1 mod 3",
      all((ec.suspense(1, n, True) % 2 == 1) == (n % 3 == 1) for n in R))
check("EC misere (observed): 2xn loses iff n = 2 or 6 mod 9",
      all((ec.suspense(2, n, True) % 2 == 1) == (n % 9 in (2, 6)) for n in R))
check("EC: suspense <= 2*floor(log2 min(m,n)) + 1 (normal), + 2 (misere)",
      all(ec.suspense(m, n, mis) <= 2 * (min(m, n).bit_length() - 1) + 1 + mis
          for m in range(1, 60) for n in range(m, 60) for mis in (False, True)))
check("EC: the bound is reached for every short side up to 59",
      all(max(ec.suspense(m, n, mis) for n in range(m, 120))
          == 2 * (m.bit_length() - 1) + 1 + mis
          for m in range(1, 60) for mis in (False, True)))

# ----------------------------------------------------------- Nonrepeating Nim
S = nn.solvers
check("NN short_local normal: same winners as ordinary Nim (<=4 heaps)",
      all(S["short_local"].wins(nn.start("short_local", *p)) == (nim_sum(p) != 0)
          for sizes, k in ((15, 2), (9, 3), (6, 4)) for p in positions(sizes, k)))
check("NN short_local normal: nim-sum 0 loses under ANY ban",
      all(not S["short_local"].wins((tuple(sorted(((a, f), (b, 0), (a ^ b, 0)))), None))
          for a in range(1, 8) for b in range(1, 8) if a != b for f in range(0, a + 1)))
for v, lim in (("medium_local", ((13, 2), (8, 3), (5, 4))), ("long_local", ((10, 2), (7, 3), (4, 4)))):
    check(f"NN {v} normal: mover wins iff nim-sum of heap values != 0",
          all(S[v].wins(nn.start(v, *p)) == nn.predict_normal(v, p)
              for sizes, k in lim for p in positions(sizes, k)))

    def tame(p, v=v):
        if max(p) <= 2:
            return len(p) % 2 == 0
        return nn.predict_normal(v, p)
    check(f"NN {v} misere (observed): misere-Nim rule on heap values",
          all(S[v].wins(nn.start(v, *p), True) == tame(p)
              for sizes, k in lim for p in positions(sizes, k)))
check("NN long_local (observed): heap value = largest k with k(k+1)/2 <= n, n <= 45",
      all(nn.heap_grundy("long_local", n) == (isqrt(8 * n + 1) - 1) // 2 for n in range(46)))
check("NN short_global normal (observed): every fresh position is a win (<=4 heaps)",
      all(S["short_global"].wins(nn.start("short_global", *p))
          for sizes, k in ((15, 2), (8, 3), (5, 4)) for p in positions(sizes, k)))
check("NN: one heap of n >= 3 is a misere win in all five variants; 1 and 2 lose",
      all(S[v].wins(nn.start(v, n), True) == (n >= 3) for v in nn.VARIANTS for n in range(1, 25)))

print(f"\n{sum(results)}/{len(results)} checks passed")
raise SystemExit(0 if all(results) else 1)
