"""Play any of the games against a perfect computer opponent.

  python3 play.py top_entails 5 7
  python3 play.py eatcakes 3x4 2x2            (add --uniform for one direction per turn)
  python3 play.py short_local 3 4 5           (or medium_local, long_local,
                                               short_global, long_global)
Options: --misere (last mover loses)   --computer-first
"""
import random
import sys

import eatcakes
import nonrepeating_nim
import top_entails


def setup(game, args, uniform):
    if game == "top_entails":
        return top_entails.solver, top_entails.start(*map(int, args))
    if game == "eatcakes":
        rects = [tuple(map(int, a.lower().split("x"))) for a in args]
        solver = eatcakes.uniform if uniform else eatcakes.free
        return solver, eatcakes.start(*rects, uniform=uniform)
    if game in nonrepeating_nim.VARIANTS:
        return nonrepeating_nim.solvers[game], nonrepeating_nim.start(game, *map(int, args))
    sys.exit(__doc__)


def main():
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) < 2:
        sys.exit(__doc__)
    misere = "--misere" in flags
    solver, state = setup(args[0], args[1:], "--uniform" in flags)
    human = "--computer-first" not in flags

    while True:
        options = solver.moves(state)
        print(f"\nPosition: {state}")
        if not options:
            mover_wins = misere
            you_win = (human == mover_wins)
            print(f"No legal move for {'you' if human else 'the computer'}. "
                  f"{'You win!' if you_win else 'Computer wins.'}")
            return
        if human:
            for i, o in enumerate(options):
                print(f"  [{i}] {o}")
            hint = "winning" if solver.wins(state, misere) else "losing"
            pick = input(f"Your move (this position is {hint} for you): ")
            if not pick.isdigit() or int(pick) >= len(options):
                print("Type one of the numbers above.")
                continue
            state = options[int(pick)]
        else:
            good = solver.winning_moves(state, misere)
            state = random.choice(good or options)
            print(f"Computer moves to {state}")
        human = not human


if __name__ == "__main__":
    main()
