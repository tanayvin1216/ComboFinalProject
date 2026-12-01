"""Eatcakes (impartial version).

The position is a collection of rectangles ("cakes").  On every turn the
mover must eat one full-length strip of width 1 out of EVERY rectangle:
either a 1 x n row or an m x 1 column.  Eating an edge strip shrinks the
rectangle; eating an interior strip splits it in two.  A 1 x n rectangle
whose row is eaten disappears.

Two readings of the rules are supported:
  uniform=False : the mover picks row-or-column separately for each rectangle
  uniform=True  : the mover picks ONE direction and uses it on every rectangle

State: sorted tuple of (m, n) rectangles.  No rectangles left = no move.
"""
from itertools import product

from core import Solver


def start(*rects, uniform=False):
    return _canon(rects, uniform)


def _canon(rects, uniform):
    rects = [r for r in rects if r[0] > 0 and r[1] > 0]
    if not uniform:                       # each cake may be turned freely
        rects = [(min(r), max(r)) for r in rects]
    return tuple(sorted(rects))


def eat_row(m, n):
    """All results of eating one 1 x n row from an m x n rectangle."""
    return {tuple(sorted(p for p in ((i, n), (m - 1 - i, n)) if p[0] > 0))
            for i in range(m)}


def eat_col(m, n):
    return {tuple(sorted((b, a) for a, b in pieces)) for pieces in eat_row(n, m)}


def make_moves(uniform):
    def moves(state):
        if not state:
            return []
        out = set()
        if uniform:
            plans = [[eat_row(m, n) for m, n in state],
                     [eat_col(m, n) for m, n in state]]
        else:
            plans = [[eat_row(m, n) | eat_col(m, n) for m, n in state]]
        for per_rect in plans:
            for choice in product(*per_rect):
                out.add(_canon([p for pieces in choice for p in pieces], uniform))
        return sorted(out)
    return moves


free = Solver(make_moves(uniform=False))
uniform = Solver(make_moves(uniform=True))


# ---------------------------------------------------------------------------
# Suspense numbers (theory for the free reading).
#
# Every cake is played on every turn, so the game lasts exactly as long as
# its longest-lived cake.  The suspense number is the length of a cake's life
# when the player who is winning it stalls and the loser hurries.
#
#   normal : mover wins  <=>  suspense is odd
#            s = 1 + max(even options) if any option is even, else 1 + min(odd)
#   misere : mover wins  <=>  suspense is even
#            s = 1 + max(odd options)  if any option is odd,  else 1 + min(even)
#
# The suspense of several cakes together is the maximum over the cakes.
# ---------------------------------------------------------------------------
_susp = {}


def suspense(m, n, misere=False):
    if m == 0 or n == 0:
        return 0
    m, n = min(m, n), max(m, n)
    key = (m, n, misere)
    if key not in _susp:
        opts = [max((suspense(a, b, misere) for a, b in pieces), default=0)
                for pieces in eat_row(m, n) | eat_col(m, n)]
        good = 1 if misere else 0         # parity the mover wants to move to
        wanted = [s for s in opts if s % 2 == good]
        _susp[key] = 1 + (max(wanted) if wanted else min(opts))
    return _susp[key]


def predict(rects, misere=False):
    """True if the mover wins (free reading), using suspense numbers."""
    total = max((suspense(m, n, misere) for m, n in rects), default=0)
    return total % 2 == (0 if misere else 1)


if __name__ == "__main__":
    for misere in (False, True):
        name = "misere" if misere else "normal"
        print(f"\nSuspense numbers, {name} play "
              f"(mover wins on {'even' if misere else 'odd'}):")
        print("  m\\n " + " ".join(f"{n:>2}" for n in range(1, 17)))
        for m in range(1, 17):
            print(f"  {m:>3} " + " ".join(f"{suspense(m, n, misere):>2}" for n in range(1, 17)))
        print(f"  losing m x n cakes for the mover ({name}), n up to 40:")
        for m in range(1, 8):
            print(f"    m={m}:", [n for n in range(1, 41) if not predict([(m, n)], misere)])

    print("\nUniform reading (one direction for all cakes), two cakes, normal play.")
    print("Rows/columns are cakes 1x1, 1x2, ..., 3x3; P = mover loses.")
    cakes = [(m, n) for m in range(1, 4) for n in range(1, 4)]
    for r in cakes:
        print(f"  {r[0]}x{r[1]} " + "".join(
            "N" if uniform.wins(start(r, q, uniform=True)) else "P" for q in cakes))
