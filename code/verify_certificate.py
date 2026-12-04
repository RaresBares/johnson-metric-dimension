#!/usr/bin/env python3
"""
Third, human-checkable verification: an algebraic certificate that the 16 x 30 (+1/-1)-matrix V
(rows indexed by the subsets R of {0,1,2,3}, encoded as bitmasks 0..15) has NO non-zero kernel
vector d in {-1,0,1}^30.

For T subset of {0,1,2,3} let F_T(v) = sum_{R subset T} (-1)^{|T \\ R|} v(R)  (Moebius functional).
The sets T are listed in an order T_1,...,T_16 and every column c is attached to one T_{j(c)} such that
   (i)   F_{T_i}(v_c) = 0             for all i < j(c),
   (ii)  F_{T_j}(v_c) = +-2 a_c       for j = j(c),
   (iii) for each j the integers {a_c : j(c)=j} are 'dissociated' (no non-trivial {-1,0,1}-combination is 0).
If sum_c d_c v_c = 0 with d ternary, apply F_{T_1}: only the columns of group 1 survive, so (iii) gives d_c = 0
on group 1; then apply F_{T_2}, etc.  Hence d = 0.
Since row R0 of V is all-ones and every other row has exactly 15 entries +1, the 15 sets
A_R = {c : V[R][c] = +1} (R != R0) are 15-subsets of {0..29} whose incidence matrix together with the all-ones
row has the same row space as V; so (see verify_mitm.py for the lemma) they form a resolving set of J(30,15).
"""
import json, itertools, sys
D = json.load(open(sys.argv[1])); V = D["V"]; order = D["order"]; slots = D["slots"]; R0 = D["R0"]; d = D["d"]
n = len(V[0]); k = n // 2
pop = lambda x: bin(x).count("1")
assert d == k + 1 and len(V) == d and all(len(r) == n and set(r) <= {1, -1} for r in V)
assert all(x == 1 for x in V[R0]) and all(sum(V[R]) == 0 for R in range(d) if R != R0)
def F(T, c): return sum((-1) ** pop(T ^ R) * V[R][c] for R in range(d) if R & T == R)
groups = {}
for c, (j, _) in enumerate(slots):
    for i in range(j): assert F(order[i], c) == 0, (c, i)
    f = F(order[j], c); assert f != 0
    assert f % 2 == 0 or order[j] == 0
    groups.setdefault(j, []).append(abs(f))
for j, a in sorted(groups.items()):
    for s in itertools.product((-1, 0, 1), repeat=len(a)):
        if any(s): assert sum(x * y for x, y in zip(s, a)) != 0, (j, a)
    print(f"group T={order[j]:04b}: |F_T| values {a}  dissociated: OK")
sets = [sorted(c for c in range(n) if V[R][c] == 1) for R in range(d) if R != R0]
if len(sys.argv) > 2:
    lines = open(sys.argv[2]).read().split("\n")[1:1 + k]
    assert [list(map(int, l.split())) for l in lines] == sets
    print("sets agree with", sys.argv[2])
print(f"CERTIFICATE OK: V has no non-zero ternary kernel vector; {len(sets)} sets resolve J({n},{k})")
