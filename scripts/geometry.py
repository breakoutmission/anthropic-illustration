"""Portable geometry extracted from the user-approved M1 workflow.
Python standard library only. Coordinates and anchor distances share local units.
"""
from pathlib import Path
import math, json

def samples(start, segments):
    pts = [start]
    for b, c, d in segments:
        a = start
        for i in range(1, 101):
            t = i / 100
            u = 1 - t
            pts.append((u ** 3 * a[0] + 3 * u * u * t * b[0] + 3 * u * t * t * c[0] + t ** 3 * d[0], u ** 3 * a[1] + 3 * u * u * t * b[1] + 3 * u * t * t * c[1] + t ** 3 * d[1]))
        start = d
    return pts

def ribbon(pts, anchors, asym):
    dist = [0]
    for p, q in zip(pts, pts[1:]):
        dist.append(dist[-1] + math.dist(p, q))
    left = []
    right = []
    tangents = []
    radii = []
    for i, (x, y) in enumerate(pts):
        p = pts[max(0, i - 1)]
        q = pts[min(len(pts) - 1, i + 1)]
        dx, dy = (q[0] - p[0], q[1] - p[1])
        length = math.hypot(dx, dy)
        tx, ty = (dx / length, dy / length)
        nx, ny = (-ty, tx)
        s = dist[i] / dist[-1]
        w = interp(anchors, s)
        bias = interp(asym, s)
        l = w * (0.5 + bias)
        r = w * (0.5 - bias)
        left.append((x + nx * l, y + ny * l))
        right.append((x - nx * r, y - ny * r))
        tangents.append((tx, ty, nx, ny))
        radii.append((l, r))
    caps = []
    for idx, sign in [(-1, 1), (0, -1)]:
        x, y = pts[idx]
        tx, ty, nx, ny = tangents[idx]
        l, r = radii[idx]
        mid = (l - r) / 2
        rad = (l + r) / 2
        arc = []
        for j in range(1, 25):
            angle = math.pi * j / 24
            n = mid + sign * rad * math.cos(angle)
            t = sign * rad * 0.85 * math.sin(angle)
            arc.append((x + nx * n + tx * t, y + ny * n + ty * t))
        caps.append(arc)
    poly = left + caps[0] + right[::-1] + caps[1]
    return 'M ' + ' L '.join((f'{x:.2f},{y:.2f}' for x, y in poly)) + ' Z'

def local_interp(a, s):
    for (x, v), (y, w) in zip(a, a[1:]):
        if s <= y:
            t = max(0, min(1, (s - x) / (y - x)))
            t = 0.65 * t + 0.35 * t * t * (3 - 2 * t)
            return v + (w - v) * t
    return a[-1][1]

interp = local_interp
anchors = json.loads((Path(__file__).resolve().parent.parent / 'assets' / 'line-calibration-parameters.json').read_text(encoding='utf-8'))['N1_original']
left_mean = sum(l for _, l, _ in anchors)/len(anchors)
right_mean = sum(r for _, _, r in anchors)/len(anchors)

def transfer(pts):
    total = sum((math.dist(p, q) for p, q in zip(pts, pts[1:])))
    if total <= 0 or total > anchors[-1][0]:
        raise ValueError('Path length must be positive and within the bundled 700-unit profile; split gestures or author a new envelope explicitly.')
    positions = sorted({0, total, max(0, total - 18)} | {s for s, _, _ in anchors if s < total})
    la = [(s, l) for s, l, _ in anchors]
    ra = [(s, r) for s, _, r in anchors]
    envelope = []
    for s in positions:
        l = local_interp(la, s)
        r = local_interp(ra, s)
        fade = max(0, min(1, s / 18, (total - s) / 18))
        l = left_mean + (l - left_mean) * (1 + fade)
        r = right_mean + (r - right_mean) * (1 + fade)
        if s == total:
            l = r = 3.6
        envelope.append((s, l, r))
    w = [(s / total, l + r) for s, l, r in envelope]
    b = [(s / total, (l - r) / (2 * (l + r))) for s, l, r in envelope]
    return (ribbon(pts, w, b), envelope)
