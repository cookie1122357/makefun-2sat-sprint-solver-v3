"""Variant v_hybrid: use the roots-only Tarjan (collect roots at first edge,
final check guards comp != 0) ONLY when the instance is sparse (m < n),
where the root-loop saving dominates; otherwise use the plain build and the
full range(size) root loop (no per-edge branch cost). Threshold m < n is
conservative: measured wins are at m << n and m ~= 0.5n; dense cases
(m >= n) skip the optimisation entirely.
"""
import os


def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
        vals = list(map(int, f.read().split()))
    t = vals[0]
    p = 1
    res = []
    for _ in range(t):
        n = vals[p]; m = vals[p + 1]; p += 2
        q = p + 2 * m
        size = 2 * n + 1
        sparse = m < n
        head = [-1] * size
        nxt = [0] * (2 * m)
        to = [0] * (2 * m)
        ec = 0
        roots = [] if sparse else None
        ra = roots.append if sparse else None
        for a, b in zip(vals[p:q:2], vals[p + 1:q:2]):
            if a + b == 0:
                continue
            u = n - a
            if sparse and head[u] < 0:
                ra(u)
            to[ec] = n + b; nxt[ec] = head[u]; head[u] = ec; ec += 1
            u = n - b
            if sparse and head[u] < 0:
                ra(u)
            to[ec] = n + a; nxt[ec] = head[u]; head[u] = ec; ec += 1
        p = q
        disc = [0] * size
        low = [0] * size
        comp = [0] * size
        ptr = head
        stk = []; dfs = []
        sa = stk.append; sp = stk.pop; da = dfs.append; dp = dfs.pop
        timer = 0; cid = 0; unsat = False
        for root in (roots if sparse else range(size)):
            if unsat:
                break
            if disc[root]:
                continue
            timer += 1
            disc[root] = timer; low[root] = timer
            sa(root)
            v = root
            while True:
                e = ptr[v]
                if e >= 0:
                    ptr[v] = nxt[e]
                    w = to[e]
                    dw = disc[w]
                    if dw == 0:
                        timer += 1
                        disc[w] = timer; low[w] = timer
                        sa(w); da(v); v = w
                    elif dw < low[v] and comp[w] == 0:
                        low[v] = dw
                else:
                    lv = low[v]
                    if lv == disc[v]:
                        cid += 1
                        while True:
                            w = sp()
                            comp[w] = cid
                            if w != n and comp[2 * n - w] == cid:
                                unsat = True
                                break
                            if w == v:
                                break
                        if unsat:
                            break
                    if dfs:
                        v = dp()
                        if lv < low[v]:
                            low[v] = lv
                    else:
                        break
        if unsat:
            res.append('UNSAT')
            continue
        if sparse:
            sat = True
            for k in range(1, n + 1):
                c1 = comp[n + k]
                if c1 and c1 == comp[n - k]:
                    sat = False
                    break
            res.append('SAT' if sat else 'UNSAT')
        else:
            res.append('UNSAT' if any(x == y for x, y in zip(comp[n + 1:], comp[n - 1::-1])) else 'SAT')
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + name.rsplit('.', 1)[0] + '.out', 'wb') as f:
        f.write(('\n'.join(res) + '\n').encode())
    os._exit(0)


main()
