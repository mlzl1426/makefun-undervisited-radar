import json, os, sys
from math import log, log1p, exp, sqrt
W = [-10.4189, .0664, .6598, -.0379, -.0222, -.0612, .012, .5048, .0949,
     .1823, -.2058, .2456, 1.3905, -.1267, .511, .6615, .8152, -.014, 2.144,
     .1871, .8096, 1.1827, .213, -.1987, .0606, -.3473, -.2113, .2538, .0652,
     .4185, .1041, -.4783, -.0178, -1.02, .0075, .6056, .6264]


def M(a):
    a = sorted(a); m = len(a)
    return a[m // 2] if m % 2 else (a[m // 2 - 1] + a[m // 2]) / 2


def P(s):
    return [(i, log(v)) for i, v in enumerate(s) if v > 0]


def L(p):
    n = len(p); x = sum(i for i, _ in p); y = sum(j for _, j in p)
    d = n * sum(i * i for i, _ in p) - x * x
    b = (n * sum(i * j for i, j in p) - x * y) / d if d else 0
    return b, (y - b * x) / n


def S(s):
    p = P(s); return L(p)[0] if len(p) > 1 else 0


def F(s):
    p = P(s)
    if len(p) < 4: return 0, .3
    b, a = L(p); r = sum((j - a - b * i) ** 2 for i, j in p)
    m = sum(j for _, j in p) / len(p); t = sum((j - m) ** 2 for _, j in p)
    return (1 - r / t if t > 0 else 0), sqrt(r / len(p))


def C(x, a, b):
    return a if x < a else b if x > b else x


def D(G):
    s = []
    for g in G:
        if float(g.get('visits', 0) or 0) >= 25000:
            p = P([float(v) for v in (g.get('daily_visits') or [])])
            s.append(L(p)[0] if len(p) > 2 else 0)
    return M(s) if s else 0


def Q(g, dr):
    d = [float(v) for v in (g.get('daily_visits') or [])]; n = len(d)
    V = float(g.get('visits', 0) or 0)
    f = float(g.get('favorites', 0) or 0) / max(1, V)
    e = float(g.get('avg_session_min', 0) or 0)
    if n > 2:
        b = M(d[-3:])
        if n > 4 and d[-1] > 2.2 * max(M(d[-5:-1]), 1): b = M(d[-4:-1])
    elif n: b = M(d)
    else: b = .5
    b = max(b, .5); s1 = S(d); s5 = S(d[-5:]) if n else 0
    ss = S([sum(d[i:i + 3]) / 3 for i in range(n - 2)]) if n > 2 else 0
    r2, no = F(d); rt = .6 * min(f / .1, 1.5) + .4 * min(e / 20, 1.5)
    nd = max(100000 - V, 1); rq = log(nd / (30 * b))
    nz = sum(v > 0 for v in d); w = min(nz, 14) / 14
    s = C(w * (.6 * ss + .4 * s5) + (1 - w) * (.01 + .05 * rt) + dr, -.06, .17)
    du = C(4 + 14 * rt, 2, 26)
    mg = log(sum(b * min(exp(C(s * min(t, du) - .05 * max(0, t - du), -3, 3.2)),
                         25) for t in range(1, 31)) / nd)
    if n > 8:
        pre = [v for v in d[:9] if v > 0]
        jp = max(d[-5:]) / max(M(pre), 1) if pre else 1
    else: jp = 1
    pk = max(range(n), key=lambda i: d[i]) if n else 0
    po = 1 if not n or pk == n - 1 else M(d[pk:]) / max(d[pk], 1)
    sp = max(d) / max(1, sum(d)) if n else 0
    su = min(d[-3:]) / max(M(d[-3:]), 1) if n > 2 else 1
    zv = [v for v in d if v > 0]; gr = zv[-1] / zv[0] if len(zv) > 1 else 1
    r3 = (sum(d[-3:]) / 3) / max(sum(d[-14:-3]) / 11, .5) if n > 13 else 1
    dv = g.get('days_since_release')
    y = 1 if (99 if dv is None else float(dv)) <= 4 else 0
    fl = log(max(min(d[-3:]), .5)) if n > 2 else log(b); lb = log(b); lv = log1p(V)
    f7 = (sum(d[-7:]) / 7) / max(M(d[-3:]), .5) if n > 6 else 1
    x = [1, lb, s1 * 10, ss * 10, s5 * 10, rq, rq * abs(rq), f * 10, e / 10, mg,
         log1p(jp), sp * 3, po, su, y, dr * 40, rt, ss * rt * 10, lv / 10, r2,
         log1p(gr), rt * lv / 10, nz / 14, (s5 - s1) * 10, log(max(r3, .05)),
         y * s5 * 10, y * lb, log1p(zv[0]) if zv else 0, mg * rt,
         y * lb * dr * 10, fl, f * e / 2, (n - 1 - pk) if n else 0, no * 3, f7,
         y * f * 10, y * e / 10]
    return 1 / (1 + exp(-C(sum(a * b for a, b in zip(W, x)), -30, 30)))


def V(data):
    G = data.get('games') or []; dr = D(G); c = []
    for g in G:
        if float(g.get('visits', 0) or 0) < 25000:
            c.append((Q(g, dr), str(g.get('id', ''))))
    c.sort(key=lambda t: (-t[0], t[1]))
    if not c or (dr < -.017 and c[0][0] < .4): return []
    pr = 13 if dr > .013 else 5.5 if dr > -.005 else 3 if dr > -.017 else 0
    m = min(round(max(sum(p for p, _ in c), pr * .4)), 10)
    bn = 0; be = -1; gn = 0
    for n in range(1, min(10, len(c)) + 1):
        p = c[n - 1][0]; gn += p / log(n + 1, 2)
        ev = gn / sum(1 / log(i + 2, 2) for i in range(max(n, m)))
        if p >= .02 and ev > be: be, bn = ev, n
    return [i for _, i in c[:bn]]


def R(a, b):
    try:
        with open(a) as f: r = V(json.load(f))
    except Exception: r = []
    try:
        with open(b, 'w') as f: json.dump({'ranked': r}, f)
    except Exception: pass


def main():
    if len(sys.argv) == 3: R(sys.argv[1], sys.argv[2]); return
    i = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    o = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    try: os.makedirs(o, exist_ok=True)
    except Exception: pass
    try: ns = os.listdir(i)
    except Exception: return
    for n in sorted(ns):
        if n.endswith('.in'): R(os.path.join(i, n), os.path.join(o, n[:-3] + '.out'))


if __name__ == '__main__': main()
