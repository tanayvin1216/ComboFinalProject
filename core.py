"""Shared tools: mex, nim-sum, and a brute-force solver for any impartial game.

A game is described by one function, moves(state) -> list of next states.
A state with no moves is terminal.
  normal play : the player who cannot move loses (last mover wins)
  misere play : the player who cannot move wins  (last mover loses)
"""
import sys
from functools import reduce
from operator import xor

sys.setrecursionlimit(1_000_000)


def mex(values):
    """Minimum excluded value: the smallest non-negative integer not in values."""
    values = set(values)
    m = 0
    while m in values:
        m += 1
    return m


def nim_sum(values):
    """XOR of all the values (binary addition without carrying)."""
    return reduce(xor, values, 0)


class Solver:
    """Exhaustive game-tree search with memoisation."""

    def __init__(self, moves):
        self.moves = moves
        self._win = {}
        self._grundy = {}

    def wins(self, state, misere=False):
        """True if the player about to move from state can force a win."""
        key = (state, misere)
        if key not in self._win:
            options = self.moves(state)
            if not options:
                self._win[key] = misere
            else:
                self._win[key] = any(not self.wins(o, misere) for o in options)
        return self._win[key]

    def winning_moves(self, state, misere=False):
        """Every move that leaves the opponent in a losing position."""
        return [o for o in self.moves(state) if not self.wins(o, misere)]

    def grundy(self, state):
        """Sprague-Grundy value (only meaningful for normal play)."""
        if state not in self._grundy:
            self._grundy[state] = mex(self.grundy(o) for o in self.moves(state))
        return self._grundy[state]
