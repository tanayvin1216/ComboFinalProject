"""Top Entails.

Stacks of coins. A move either
  * splits one stack into two smaller non-empty stacks, or
  * removes the top coin of one stack -- and then the NEXT player must play
    on that same stack (an "entailing" move).

If the entailed stack is empty the next player has no legal move.

State: (stacks, entailed)
  stacks   -- sorted tuple of stack sizes (empty stacks dropped)
  entailed -- None, or the size of the stack the mover is forced to play on
              (0 means the forced stack is empty: no legal move)
"""
from core import Solver, mex, nim_sum

LOONY = "L"


def start(*stacks):
    return (tuple(sorted(s for s in stacks if s > 0)), None)


def _replace(stacks, i, new):
    rest = stacks[:i] + stacks[i + 1:]
    return tuple(sorted(rest + tuple(x for x in new if x > 0)))


def moves(state):
    stacks, entailed = state
    if entailed == 0:
        return []
    out = set()
    for i, s in enumerate(stacks):
        if entailed is not None and s != entailed:
            continue
        out.add((_replace(stacks, i, (s - 1,)), s - 1))      # take top coin
        for a in range(1, s // 2 + 1):                        # split
            out.add((_replace(stacks, i, (a, s - a)), None))
    return sorted(out, key=lambda st: (st[0], -1 if st[1] is None else st[1]))


solver = Solver(moves)


# ---------------------------------------------------------------------------
# Normal play theory: every stack is a nimber or "loony".
#
# S(n) = set of nim-values m such that the player who moves in stack n wins
#        when the rest of the position has nim-sum m.
#   S(0) = {}                       (nothing to do in an empty stack)
#   S(n) = { g(a) xor g(b) : a+b=n, a and b not loony }  union  (N \ S(n-1))
# g(n) = mex S(n);  n is loony when S(n) is everything.
#
# S(n) is always finite or cofinite, so we store it exactly as
# (finite_set, is_complement).
# ---------------------------------------------------------------------------
def stack_values(limit):
    """Return g[0..limit] where g[n] is a nim-value or LOONY."""
    g = [0]
    S = (frozenset(), False)
    for n in range(1, limit + 1):
        split = {g[a] ^ g[n - a] for a in range(1, n // 2 + 1)
                 if g[a] != LOONY and g[n - a] != LOONY}
        F, co = S
        if co:                       # S(n-1) = N \ F   ->  complement is F
            S = (frozenset(split | F), False)
            g.append(mex(S[0]))
        else:                        # S(n-1) = F       ->  complement is N \ F
            S = (frozenset(F - split), True)
            g.append(min(S[0]) if S[0] else LOONY)
    return g


def predict_normal(stacks, g):
    """True if the mover wins the (un-entailed) position, by the theory."""
    vals = [g[s] for s in stacks]
    if LOONY in vals:
        return True
    return nim_sum(vals) != 0


def predict_misere(stacks):
    """Misere play: the mover LOSES exactly when every stack is odd."""
    return not stacks or any(s % 2 == 0 for s in stacks)


if __name__ == "__main__":
    g = stack_values(3000)
    print("Top Entails, normal play: nim-values of a single stack (L = loony)")
    for row in range(0, 60, 15):
        print("  n: " + " ".join(f"{n:>2}" for n in range(row, row + 15)))
        print("  g: " + " ".join(f"{g[n]:>2}" for n in range(row, row + 15)))
    print("  loony stacks up to 3000:", [n for n in range(3001) if g[n] == LOONY])
    print("  zero-value stacks up to 100:", [n for n in range(101) if g[n] == 0])
    print("\nNormal play: mover wins iff some stack is loony or the nim-sum is non-zero.")
    print("Misere play: mover loses iff every stack is odd.")
    print("  single stacks 1..20, misere:",
          "".join("N" if solver.wins(start(n), True) else "P" for n in range(1, 21)))
