"""Nonrepeating Nim: Nim where a move may not repeat an earlier one.

Taking b beans from heap H creates a restriction, depending on the variant:

  short_local   b may not be taken from H on the very next move
  medium_local  b may not be taken from H until another move is made in H
  long_local    b may never again be taken from H
  short_global  b may not be taken from ANY heap on the very next move
  long_global   b may never again be taken from any heap

State: (heaps, ban)
  local variants : heaps is a sorted tuple of (size, mark); ban is unused (None)
        short/medium: mark = the banned amount for that heap (0 = none)
        long        : mark = sorted tuple of amounts already taken from it
  global variants: heaps is a sorted tuple of sizes
        short: ban = the amount just taken (0 = none)
        long : ban = sorted tuple of all amounts taken so far
"""
from core import Solver, nim_sum

VARIANTS = ["short_local", "medium_local", "long_local", "short_global", "long_global"]


def start(variant, *sizes):
    sizes = [s for s in sizes if s > 0]
    if variant in ("short_local", "medium_local"):
        return (tuple(sorted((s, 0) for s in sizes)), None)
    if variant == "long_local":
        return (tuple(sorted((s, ()) for s in sizes)), None)
    if variant == "short_global":
        return (tuple(sorted(sizes)), 0)
    return (tuple(sorted(sizes)), ())


def make_moves(variant):
    def moves(state):
        heaps, ban = state
        out = set()
        for i, heap in enumerate(heaps):
            rest = heaps[:i] + heaps[i + 1:]
            size = heap if "global" in variant else heap[0]
            for b in range(1, size + 1):
                left = size - b
                if variant == "short_local":
                    if b == heap[1]:
                        continue
                    rest0 = tuple((s, 0) for s, _ in rest)   # old bans expire
                    new = rest0 + (((left, b),) if left else ())
                    out.add((tuple(sorted(new)), None))
                elif variant == "medium_local":
                    if b == heap[1]:
                        continue
                    new = rest + (((left, b),) if left else ())
                    out.add((tuple(sorted(new)), None))
                elif variant == "long_local":
                    if b in heap[1]:
                        continue
                    used = tuple(sorted(heap[1] + (b,)))
                    new = rest + (((left, used),) if left else ())
                    out.add((tuple(sorted(new)), None))
                elif variant == "short_global":
                    if b == ban:
                        continue
                    new = rest + ((left,) if left else ())
                    out.add((tuple(sorted(new)), b))
                else:  # long_global
                    if b in ban:
                        continue
                    new = rest + ((left,) if left else ())
                    out.add((tuple(sorted(new)), tuple(sorted(ban + (b,)))))
        return sorted(out)
    return moves


solvers = {v: Solver(make_moves(v)) for v in VARIANTS}


def heap_grundy(variant, size, mark=None):
    """Grundy value of one heap in a local variant where heaps are independent
    (medium_local and long_local), so a position's value is the nim-sum."""
    if mark is None:
        mark = () if variant == "long_local" else 0
    return solvers[variant].grundy((((size, mark),), None) if size else ((), None))


def predict_normal(variant, sizes):
    """Mover wins a fresh medium/long-local position iff the nim-sum is non-zero."""
    return nim_sum(heap_grundy(variant, s) for s in sizes) != 0


if __name__ == "__main__":
    from itertools import combinations_with_replacement as cwr

    N = 24
    print("Grundy value of one fresh heap of n beans (heaps are independent):")
    print("  n            " + " ".join(f"{n:>2}" for n in range(N + 1)))
    for v in ("medium_local", "long_local"):
        print(f"  {v:<12} " + " ".join(f"{heap_grundy(v, n):>2}" for n in range(N + 1)))

    for v in VARIANTS:
        for misere in (False, True):
            name = "misere" if misere else "normal"
            two = [h for h in cwr(range(1, 10), 2) if not solvers[v].wins(start(v, *h), misere)]
            three = [h for h in cwr(range(1, 7), 3) if not solvers[v].wins(start(v, *h), misere)]
            print(f"\n{v}, {name} play -- positions the mover LOSES:")
            print("  two heaps  (sizes 1-9):", two)
            print("  three heaps (sizes 1-6):", three)
