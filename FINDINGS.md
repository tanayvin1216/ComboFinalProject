# Findings: Top Entails, Eatcakes, Nonrepeating Nim

Every statement below is checked by exhaustive search in `verify.py`.
Statements are labelled:

- **Theorem** – proved here.
- **Observation** – true for every case the computer checked (range given), no proof yet. These are the open questions.

Vocabulary: a position is **N** if the player about to move wins, **P** if the
player about to move loses. *Normal play*: a player with no legal move loses.
*Misère play*: a player with no legal move wins (the last mover loses).
The **nim-sum** is XOR, written ⊕.

| Game | What decides normal play | What decides misère play |
|---|---|---|
| Top Entails | nim-sum of stack values, plus "loony" stacks | parity: P iff every stack is odd |
| Eatcakes | parity of the largest suspense number (not a nim-sum) | same, with the parities swapped |
| Nonrepeating Nim, short local | ordinary nim-sum of heap sizes | differs from misère Nim (tables only) |
| Nonrepeating Nim, medium / long local | nim-sum of per-heap Grundy values | misère-Nim rule on those values (observed) |
| Nonrepeating Nim, short / long global | not a sum; solved by search | solved by search |

In every nim-sum game the rule is the same: **you win by moving to nim-sum 0,
and you lose when you are handed nim-sum 0.**

---

## 1. Top Entails

Rules: split a stack into two smaller stacks, or remove the top coin of a
stack, in which case the opponent must move in that same stack. If that stack
is now empty the opponent has no legal move.

### 1.1 Normal play

For each stack size n define a set S(n) of nim-values:

- S(0) = ∅
- S(n) = { g(a) ⊕ g(b) : a + b = n, a, b ≥ 1, neither loony } ∪ (ℕ \ S(n−1))

and g(n) = mex S(n). If S(n) = ℕ the stack is **loony**.

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| g | 0 | L | 0 | L | 1 | 0 | 2 | 1 | 3 | 0 | 1 | 3 | 4 | 0 | 3 | 4 | 2 | 5 | 1 | 6 | 2 |

These agree with *Winning Ways*. The loony stacks up to 3000 are 1, 3, 2403
and 2505 (West found the next one at 33,243, and no others below 600,000).
All of them are odd.

**Theorem 1.1.** Consider positions whose stacks are all smaller than a bound
below which every loony stack is odd (600,000 works). With no stack entailed:

- (a) if no stack is loony, the position is P iff g(n₁) ⊕ … ⊕ g(n_k) = 0;
- (b) if some stack is loony, the position is N.

When the mover is entailed to play in stack n:

- (c) if no other stack is loony and the others have nim-sum m, the mover wins iff m ∈ S(n);
- (d) if some other stack is loony, the mover wins iff n is odd.

*Proof.* Induction on the number of coins, all four parts together.

(c) The mover must play in n. A split into a, b with a loony part hands the
opponent a win by (b). A split with no loony part wins iff g(a) ⊕ g(b) = m by
(a). Removing the top coin entails the opponent in n−1 with the same others,
and by (c) that wins iff m ∉ S(n−1). Together: the mover wins iff m ∈ S(n).
For n = 0 there is no move and S(0) = ∅.

(d) Any split leaves an un-entailed position containing a loony stack, which
the opponent wins by (b). So the mover must remove the top coin, entailing the
opponent in n−1 with a loony stack still elsewhere. With n = 0 the mover is
stuck and loses, so the mover wins iff n is odd.

(a) Let x be the nim-sum. A move in stack nᵢ faces "others" of nim-sum
mᵢ = x ⊕ g(nᵢ), and by the argument of (c) it can win iff mᵢ ∈ S(nᵢ).
If x = 0 then mᵢ = g(nᵢ) = mex S(nᵢ) ∉ S(nᵢ) for every i: no winning move.
If x ≠ 0, pick i with g(nᵢ) ⊕ x < g(nᵢ), as in Nim. Then mᵢ < mex S(nᵢ), so
mᵢ ∈ S(nᵢ) and there is a winning move.

(b) If exactly one stack L is loony, the others have some nim-sum m, and
m ∈ S(L) = ℕ, so a winning move in L exists by the argument of (c). If two or
more are loony, remove the top coin of one of them, L. Since L is odd, the
opponent is entailed in the even stack L−1 with a loony stack elsewhere, and
loses by (d). ∎

So the practical rule is: **a loony stack on the board is an instant win;
otherwise play Nim with the values g(n).** With stacks {4, 6, 8} the values
are 1, 2, 3, nim-sum 0, so the mover loses.

Part (d) is a small pattern of its own: next to a loony stack, an entailed
stack is just a parity race.

### 1.2 Misère play

**Theorem 1.2.** In misère Top Entails, with no stack entailed, the mover
loses iff there is at least one stack and every stack is odd. When entailed
in stack n, the mover wins if n is even (including n = 0) and loses if n is
odd, whatever the other stacks are.

*Proof.* Induction on the number of coins.

*Entailed, n = 0.* No legal move, so the mover wins.

*Entailed, n = 1.* The only move removes the coin and leaves the opponent
entailed in 0, who wins.

*Entailed, n odd, n ≥ 3.* Removing the top coin entails the opponent in the
even stack n−1, who wins. Any split of an odd stack creates an even stack and
no entailment, and the opponent wins by the un-entailed case below.

*Entailed, n = 2.* Remove the top coin; the opponent is entailed in 1 and loses.

*Entailed, n even, n ≥ 4.* Remove the top coin; the opponent is entailed in
the odd stack n−1 ≥ 3 and loses.

*Un-entailed, some stack n even.* Remove its top coin; the opponent is
entailed in the odd stack n−1 and loses.

*Un-entailed, all stacks odd, at least one stack.* Removing a top coin
entails the opponent in an even stack (possibly 0), who wins. Splitting an
odd stack creates an even stack, and the opponent wins. ∎

Misère Top Entails is far simpler than normal play: no nim-sum is needed,
only parity, and the winning move is always "take the top coin of an even
stack". The empty position is the one exception to "all odd loses".

---

## 2. Eatcakes

Rules: on each turn the mover eats one full-length strip of width 1 from
**every** rectangle, a row or a column, chosen separately for each rectangle.
Edge strips shrink the rectangle, interior strips split it, and a 1 × n
rectangle whose row is eaten disappears. With no rectangles left there is no
move.

(The rule sheet can also be read as "one direction for all rectangles on a
given turn". `eatcakes.py` solves that reading too, with `uniform=True`, but
the theory below is for the per-rectangle reading. For a single rectangle the
two readings are the same game.)

### 2.1 Nim-sums do not apply

Because every cake is played on every turn, this is a *join* of games, not a
sum, so Sprague–Grundy theory does not apply. Two 1 × 1 cakes show it: in a
sum of two identical games the mover loses, but here the mover eats both and
wins. What matters is **how long each cake lasts**, because the game ends
exactly when the longest-lived cake does.

### 2.2 Suspense numbers

For a collection C of cakes define s(C) for normal play:

- s(∅) = 0;
- for one cake R, look at s of each option (an option is the 0, 1 or 2 pieces left behind): if some option is even, s(R) = 1 + the **largest even** option; otherwise s(R) = 1 + the **smallest odd** option;
- s(C) = the maximum of s(R) over the cakes R in C.

For misère play define s⁻ the same way with "even" and "odd" exchanged.

**Theorem 2.1.** In normal play the mover wins iff s(C) is odd. In misère
play the mover wins iff s⁻(C) is even.

*Proof (normal).* Induction on total area. The empty collection has s = 0 and
the mover loses. Call a cake *odd* or *even* by its suspense number. An even
cake has only odd options, each at least s − 1. An odd cake has an even
option equal to s − 1, and every even option is at most s − 1.

If s(C) is odd, let R\* be a cake attaining the maximum. Take the largest
even option in every odd cake and the smallest odd option in every even cake.
R\* contributes s(C) − 1, which is even. Other odd cakes contribute even
numbers at most s(C) − 1. Even cakes have s ≤ s(C) − 1 and contribute at most
s(C) − 2. The new maximum is s(C) − 1, even, so the opponent loses.

If s(C) is even and C is not empty, let R\* attain the maximum. Whatever the
mover does, R\* becomes something odd and at least s(C) − 1. An even
contribution can only come from an odd cake R, and is at most
s(R) − 1 ≤ s(C) − 2. So the new maximum is odd and the opponent wins.

The misère proof is the same with the parities exchanged; the empty
collection has s⁻ = 0, even, and the mover wins. ∎

The suspense number is also the length of the game when the winner stalls and
the loser hurries.

Normal play, s(m × n):

| m \ n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 1 | 2 | 3 | 3 | 3 | 2 | 3 | 3 | 3 | 2 | 3 | 3 |
| 3 | 1 | 3 | 2 | 3 | 3 | 3 | 3 | 2 | 3 | 3 | 2 | 3 |
| 4 | 1 | 3 | 3 | 4 | 5 | 5 | 5 | 5 | 5 | 3 | 3 | 4 |
| 5 | 1 | 3 | 3 | 5 | 4 | 5 | 5 | 5 | 5 | 3 | 5 | 5 |
| 6 | 1 | 2 | 3 | 5 | 5 | 4 | 5 | 5 | 5 | 5 | 4 | 5 |
| 7 | 1 | 3 | 3 | 5 | 5 | 5 | 4 | 5 | 5 | 5 | 5 | 5 |
| 8 | 1 | 3 | 2 | 5 | 5 | 5 | 5 | 6 | 7 | 7 | 7 | 7 |

Example: cakes 2 × 2 and 4 × 5 have suspense 2 and 5; the maximum is odd, so
the mover wins, and the small cake is irrelevant.

### 2.3 Thin cakes, normal play

**Theorem 2.2.** A 1 × n cake is always a win for the mover (eat the row).

**Theorem 2.3.** A 2 × n cake is P iff n ≡ 2 (mod 4). Its suspense is 1 for
n = 1, 2 when n ≡ 2 (mod 4), and 3 otherwise.

*Proof.* Induction on n. The row move leaves 1 × n, suspense 1. A column move
leaves 2 × a and 2 × b with a + b = n − 1. An even option needs both pieces
to have suspense at most 2 with one equal to 2, so each piece has width 0, 1
or ≡ 2 (mod 4), and at least one is ≡ 2. Then n − 1 ≡ 2, 3 or 0 (mod 4), that
is n ≡ 3, 0 or 1. For those n (n ≥ 3) such a split exists, so the cake is N
with suspense 1 + 2 = 3. If n ≡ 2 (mod 4) no option is even, the smallest odd
option is 1, and the suspense is 2. ∎

**Theorem 2.4.** A 3 × n cake is P iff n ≥ 3 and n ≡ 0 or 3 (mod 8). Its
suspense is then 2; otherwise it is 3 (or 1 when n = 1).

*Proof.* Induction on n. Row moves leave 2 × n, or two copies of 1 × n
(suspense 1). Column moves leave 3 × a and 3 × b with a + b = n − 1. By
Theorem 2.3 the option 2 × n is even iff n ≡ 2 (mod 4). A column option is
even iff both widths are 0, 1 or of P type (≡ 0 or 3 mod 8, at least 3) and
at least one is of P type; the possible sums are 0, 1, 3, 4, 6 (mod 8), giving
n ≡ 1, 2, 4, 5, 7. Together with n ≡ 2, 6 from the row move, an even option
exists exactly when n ≢ 0, 3 (mod 8), and one checks the needed pieces exist
for every such n ≥ 2. For n ≡ 0 or 3 every option is odd, the smallest is 1,
and the suspense is 2. ∎

**Observation 2.5** (n ≤ 199). A 4 × n cake is P iff n ≡ 4 (mod 8), and a
5 × n cake is P iff n ≡ 5 (mod 8). Rows 6 and 7 look periodic with period 16
(P at n ≡ 6, 11, 0 and at n ≡ 7, 14, from n = 6 and 7 on). Squares are
*not* always P: 11 × 11 is N.

### 2.4 Thin cakes, misère play

**Theorem 2.6.** In misère play a 1 × n cake is P iff n ≡ 1 (mod 3).

*Proof.* Induction on n. Eating the row leaves nothing (s⁻ = 0, even). Eating
a cell leaves 1 × a and 1 × b with a + b = n − 1. The cake is N iff some
option is odd, which needs every non-empty piece to be of P type, so by
induction every non-empty piece has length ≡ 1 (mod 3). One piece gives
n ≡ 2, two pieces give n ≡ 0. If n ≡ 1 neither is possible, so the cake is P
with s⁻ = 1; otherwise it is N with s⁻ = 2. ∎

**Observation 2.7** (n ≤ 199). In misère play a 2 × n cake is P iff n ≡ 2 or
6 (mod 9).

### 2.5 The game is short

**Theorem 2.8.** Let j = ⌊log₂ min(m, n)⌋. Then s(m × n) ≤ 2j + 1 and
s⁻(m × n) ≤ 2j + 2. So with best play an Eatcakes game lasts at most
2⌊log₂ k⌋ + 2 turns, where k is the largest short side on the table.

*Proof (normal).* Induction on area. Every piece of every option has short
side at most that of the cake, so by induction every option is at most 2j + 1.
If the cake is odd, s = 1 + (an even option) ≤ 1 + 2j. If the cake is even,
s = 1 + (smallest odd option) ≤ 1 + s(middle cut across the short side). The
middle cut leaves pieces with short side at most (min(m, n) − 1)/2 < 2ʲ, so
by induction they are at most 2(j − 1) + 1, and s ≤ 2j. (For j = 0 the cut
leaves nothing and s ≤ 1.) The misère proof is identical with parities
exchanged. ∎

**Observation 2.9.** The bound is attained for every short side from 1 to 59,
in both normal and misère play.

---

## 3. Nonrepeating Nim

Taking b beans from heap H creates a ban. A player with beans on the table
but no legal move is treated like any player who cannot move.

### 3.1 Short local: b may not be taken from H on the next move

**Theorem 3.1.** In normal play, a position with nim-sum 0 is P whatever the
current ban is, and a position with no ban and nim-sum ≠ 0 is N. So Short
Local Nim has exactly the same winners as Nim.

*Proof.* Call a position *zero* if the nim-sum of its heap sizes is 0. We show
that the second player wins any zero position, by always moving back to a
zero position. Suppose the opponent moves from a zero position by taking b
from heap H, which shrinks from h + b to h. The other heaps have nim-sum
h + b. Nim's winning reply changes one heap so that the nim-sum is 0 again.
That reply is never in H: it would have to change h into h + b, which is
larger. So the reply is in another heap, and the only ban in force is on H.
The reply is legal and the position is zero again. The opponent eventually
has no move. From a fresh non-zero position the first player makes the Nim
move and becomes that second player. ∎

Misère play is different from misère Nim. With heaps (2, 2), misère Nim is a
loss for the mover, but here the mover wins by taking a whole heap: the
single heap of 2 that remains is P by Theorem 3.8 (if the opponent takes 1,
the last bean is banned and the mover is stuck, which wins in misère).

### 3.2 Medium local and long local

- Medium local: b may not be taken from H until another move is made in H.
- Long local: b may never again be taken from H.

Here each heap carries its own ban and nothing crosses between heaps, so the
game is an ordinary sum and Sprague–Grundy applies.

**Theorem 3.2.** In normal play a position is P iff the nim-sum of the
Grundy values of its heaps is 0. In particular two equal fresh heaps are
always P (copy the opponent's move in the other heap).

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| medium local | 0 | 1 | 1 | 2 | 3 | 3 | 2 | 4 | 5 | 5 | 6 | 7 | 7 | 6 | 4 | 8 | 9 |
| long local | 0 | 1 | 1 | 2 | 2 | 2 | 3 | 3 | 3 | 3 | 4 | 4 | 4 | 4 | 4 | 5 | 5 |

Example: in both variants heaps (1, 2) are P, since both heaps have value 1.
In ordinary Nim (1, 2) is N.

**Theorem 3.3.** In Long Local Nim the Grundy value of a fresh heap of n is
at most the largest k with k(k+1)/2 ≤ n.

*Proof.* A Grundy value never exceeds the length of the longest play. A play
on one heap removes distinct amounts with total at most n, and k + 1 distinct
positive integers sum to at least (k+1)(k+2)/2 > n. ∎

**Observation 3.4** (n ≤ 45). Equality holds: the value of a fresh long-local
heap is exactly the largest k with k(k+1)/2 ≤ n, i.e. ⌊(√(8n+1) − 1)/2⌋. The
values change at the triangular numbers 1, 3, 6, 10, 15, … Two fresh heaps
are then P iff they lie between the same two triangular numbers.

The medium-local values have no formula we could find.

**Theorem 3.5.** In both variants a fresh heap of 1 or 2 is the same game as
a Nim heap of size 1.

*Proof.* From 1 the only move empties the heap. From 2, taking 2 empties it,
and taking 1 leaves one bean that can never be taken (taking 1 is banned and
no other move in that heap exists). Either way the heap allows exactly one
more move. ∎

**Observation 3.6** (up to 4 heaps, sizes up to 13 / 10). Misère play follows
the misère-Nim rule applied to the values: if every heap is 1 or 2, the mover
wins iff the number of heaps is even; otherwise the mover wins iff the nim-sum
of the values is non-zero.

### 3.3 Short global and long global

- Short global: b may not be taken from any heap on the next move.
- Long global: b may never again be taken from any heap.

The ban is shared by all heaps, so these are not sums and there is no
nim-sum rule. `nonrepeating_nim.py` prints the P-positions found by search.

**Observation 3.7** (up to 4 heaps, sizes up to 15 / 8 / 5). In Short Global
Nim, normal play, every fresh non-empty position is a win for the first
player. For one heap this is trivial (take everything).

Long global, two heaps, normal play, sizes up to 9: the mover loses at
(1,3), (1,4), (1,5), (2,2), (2,3), (2,4), (6,6), (6,7), (6,8), (6,9), (7,8),
(7,9), (8,8), (8,9). No pattern found.

### 3.4 One heap, misère, all five variants

**Theorem 3.8.** In every variant, misère play, a single fresh heap of n is P
for n = 1 and n = 2, and N for n ≥ 3.

*Proof.* n = 1: the only move is the last move. n = 2: taking 2 is the last
move; taking 1 leaves one bean with "take 1" banned, so the opponent cannot
move and the mover has again made the last move. n ≥ 3: take n − 1. One bean
is left, the banned amount n − 1 is not 1, so the opponent must take it and
makes the last move. ∎

---

## References

- E. R. Berlekamp, J. H. Conway, R. K. Guy, *Winning Ways for your Mathematical Plays* (Top Entails and entailing moves, ch. 12; joins and suspense numbers, ch. 9; Nonrepeating Nim, ch. 15).
- J. West, "New Values for Top Entails", in *Games of No Chance*, MSRI Publications 29, 1996. https://library.slmath.org/books/Book29/files/west.pdf
- U. Larsson, R. J. Nowakowski, C. P. Santos, "Impartial games with entailing moves", 2021. https://arxiv.org/abs/2101.11699
- OEIS A081176, loony stack sizes in Top Entails. https://oeis.org/A081176
