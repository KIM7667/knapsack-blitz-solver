"""Exact 0/1 knapsack solver (Python 3.13, standard library only).

Reads the batch from /input/<id>.in (the only file in /input) and writes
one answer line per case to /output/<id>.out. Standard input is closed
and standard output is not read.

Per case the cheapest exact method is picked from the bounds the brief
guarantees:
  * every usable item fits            -> sum of values
  * n * W <= 2,000,000                -> DP over capacities
  * n * total value <= 2,000,000      -> DP over values
  * n <= 30                           -> meet in the middle
Usable = weight <= W and value > 0. At least one bound always holds,
so the cheapest of the three cost estimates is always fast.
"""
import os
from bisect import bisect_right


def dp_capacity(items, W):
    """Max value with capacity W. dp[w] = best value at exact weight <= w.

    The slice on the right is built from the old row (a copy), so each
    item is used at most once. The inner loop runs entirely in C:
    map(val.__add__, old) adds the item's value to every old cell and
    map(max, ...) folds that into the row cell by cell, with no
    Python-level per-cell compare/add or generator step.
    """
    dp = [0] * (W + 1)
    for wt, val in items:
        old = dp[:W + 1 - wt]
        dp[wt:] = list(map(max, dp[wt:], map(val.__add__, old)))
    return dp[W]


def dp_value(items, total_v, W):
    """Min weight to reach each exact value; answer is the largest
    value whose min weight fits. Same slice trick and C-level map
    inner loop as dp_capacity, with min in place of max."""
    INF = 1 << 62
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for wt, val in items:
        old = dp[:total_v + 1 - val]
        dp[val:] = list(map(min, dp[val:], map(wt.__add__, old)))
    for v in range(total_v, -1, -1):
        if dp[v] <= W:
            return v
    return 0


def _subsets(items, W):
    """All (weight, value) pairs of subsets of items, weight <= W."""
    subs = [(0, 0)]
    for wt, val in items:
        subs += [(w + wt, v + val) for w, v in subs if w + wt <= W]
    return subs


def meet_in_middle(items, W):
    """Split in half; the right half is pruned to its Pareto frontier
    (sorted by weight, strictly increasing value), then each left
    subset takes the best right partner by binary search."""
    k = len(items) // 2
    left = _subsets(items[:k], W)
    right = _subsets(items[k:], W)
    right.sort()
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    for w, v in left:
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            tot = v + rv[i]
            if tot > ans:
                ans = tot
    return ans


def solve_case(items, W, tot_w, tot_v):
    if not items:
        return 0
    if tot_w <= W:
        return tot_v
    n = len(items)
    c_cap = n * (W + 1)
    c_val = n * (tot_v + 1)
    c_mitm = (1 << (n // 2)) + (1 << (n - n // 2))
    if c_cap <= c_val and c_cap <= c_mitm:
        return dp_capacity(items, W)
    if c_val <= c_mitm:
        return dp_value(items, tot_v, W)
    return meet_in_middle(items, W)


def main():
    names = [x for x in os.listdir('/input') if x.endswith('.in')]
    name = names[0] if names else os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read().split()
    it = iter(map(int, data))
    nxt = it.__next__
    t = nxt()
    out = []
    for _ in range(t):
        n = nxt()
        W = nxt()
        items = []
        tot_w = 0
        tot_v = 0
        for _ in range(n):
            w = nxt()
            v = nxt()
            if w <= W and v > 0:
                items.append((w, v))
                tot_w += w
                tot_v += v
        out.append(str(solve_case(items, W, tot_w, tot_v)))
    os.makedirs('/output', exist_ok=True)
    stem = name[:-3] if name.endswith('.in') else name
    with open('/output/' + stem + '.out', 'w') as f:
        f.write('\n'.join(out))
        f.write('\n')


if __name__ == '__main__':
    main()
