#!/usr/bin/env python3
"""
Independent verification (different algorithm from verify_bruteforce.c) that a family
A_1..A_m of k-subsets of [n], n = 2k, is a resolving set of the Johnson graph J(n,k).

Facts used (elementary):
  * dist_J(S,A) = k - |S ∩ A| for k-subsets S, A.
  * Two distinct k-subsets S != S' have the same distance vector  <=>  d = 1_S - 1_S' is a
    non-zero vector in {-1,0,1}^n with  sum(d) = 0  and  <1_{A_i}, d> = 0 for all i.
    Conversely, any non-zero d in {-1,0,1}^n with sum(d)=0 has j entries +1 and j entries -1
    with 1 <= j <= k, and since n - 2j >= k - j one can pick a (k-j)-set C disjoint from supp(d);
    then S = supp+(d) ∪ C and S' = supp-(d) ∪ C are distinct k-subsets with d = 1_S - 1_S'.
  Hence: the family is resolving  <=>  the (m+1) x n matrix M = [all-ones row ; incidence rows]
  has no non-zero kernel vector in {-1,0,1}^n.
The kernel condition is checked exactly by meet-in-the-middle: enumerate all 3^(n/2) ternary
vectors on the left half of the columns and on the right half, and look for M_L x = -M_R y.
Vectors M x in Z^(m+1) (entries in [-n/2, n/2]) are encoded EXACTLY in two int64 words using
balanced base-(n+1) digits; a 64-bit mix is only used to pre-filter candidates, every candidate
is then compared exactly on both words.
"""
import sys
import numpy as np

def read(fn):
    with open(fn) as f:
        n, k, m = map(int, f.readline().split())
        sets = [sorted(map(int, f.readline().split())) for _ in range(m)]
    for A in sets:
        assert len(A) == k and len(set(A)) == k and min(A) >= 0 and max(A) < n
    assert n == 2 * k
    return n, k, m, sets

def half_keys(cols_w1, cols_w2):
    """cols_w?: list of python ints (encodings of the columns); returns arrays over all ternary combos"""
    K1 = np.zeros(1, dtype=np.int64); K2 = np.zeros(1, dtype=np.int64)
    for c1, c2 in zip(cols_w1, cols_w2):
        K1 = np.concatenate([K1 - c1, K1, K1 + c1])
        K2 = np.concatenate([K2 - c2, K2, K2 + c2])
    return K1, K2

def main(fn):
    n, k, m, sets = read(fn)
    rows = [[1] * n] + [[1 if c in set(A) else 0 for c in range(n)] for A in sets]   # (m+1) x n
    r = len(rows)
    B = n + 1                                  # balanced digits lie in [-n/2, n/2], B = n+1 > 2*(n/2)
    h = (r + 1) // 2
    assert B ** h < 2 ** 62 and B ** (r - h) < 2 ** 62, "word overflow"
    enc1 = [sum(rows[i][c] * B ** i for i in range(h)) for c in range(n)]
    enc2 = [sum(rows[i][c] * B ** (i - h) for i in range(h, r)) for c in range(n)]
    half = n // 2
    L1, L2 = half_keys(enc1[:half], enc2[:half])
    R1, R2 = half_keys(enc1[half:], enc2[half:])
    R1 = -R1; R2 = -R2
    P = np.int64(0x9E3779B97F4A7C15 - (1 << 64))
    with np.errstate(over='ignore'):
        HL = L1 * P + L2
        HR = R1 * P + R2
    order = np.argsort(HR, kind='stable')
    HRs = HR[order]
    lo = np.searchsorted(HRs, HL, side='left'); hi = np.searchsorted(HRs, HL, side='right')
    idx = np.nonzero(hi > lo)[0]
    exact = 0
    for i in idx:
        for j in order[lo[i]:hi[i]]:
            if L1[i] == R1[j] and L2[i] == R2[j]:
                exact += 1
    # exactly one solution is always present: x = 0, y = 0
    nontrivial = exact - 1
    print(f"n={n} k={k} m={m}: ternary vectors per half = {len(L1)}; candidate matches = "
          f"{int((hi-lo).sum())}; exact kernel vectors in {{-1,0,1}}^n (non-zero) = {nontrivial}")
    if nontrivial == 0:
        print(f"RESULT: RESOLVING SET of size {m} for J({n},{k})  (conjectured metric dimension k+1 = {k+1})")
        return 0
    print("RESULT: NOT resolving"); return 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
