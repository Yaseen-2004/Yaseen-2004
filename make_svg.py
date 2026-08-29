"""Generate a rotating 3D constellation of the user's repositories, as SVG.

GitHub's markdown renderer runs no JavaScript, so a live 3D scene is not
possible. What it does render is an SVG referenced as an image, including SMIL
animation. So the 3D is real but precomputed: each repository is placed on a
sphere, the sphere is rotated through N frames, each frame is projected with a
perspective divide, and the resulting screen positions become the keyframes of
an <animate> element.

That yields true perspective motion - nearer nodes sweep wider and are drawn
larger and brighter - with no script of any kind.
"""

import json
import math
from pathlib import Path

W, H = 900, 380
FRAMES = 72
DURATION = 30           # seconds for a full revolution
FOCAL = 620
CAM_DIST = 640
RADIUS = 165
TILT = -0.28

# Colours chosen to read on both the light and dark GitHub themes, over the
# panel the SVG paints itself.
BG_TOP, BG_BOTTOM = "#0d1117", "#161d27"
EDGE = "#2b3947"
ACCENT = "#5fb6d6"
INK = "#e6edf3"
DIM = "#8b98a5"
LANG_COLOUR = {
    "Python": "#5fb6d6",
    "Java": "#d4a340",
    "CSS": "#b98be0",
    None: "#6f7c8a",
}


def load(path="profile_repos.json"):
    repos = json.loads(Path(path).read_text(encoding="utf-8"))
    # Newest first so the freshest work sits where the eye lands.
    repos.sort(key=lambda r: r.get("updated_at", ""), reverse=True)
    return repos


def sphere(n):
    """Fibonacci sphere - even spacing, no clustering at the poles."""
    points = []
    for i in range(n):
        phi = math.acos(1 - 2 * (i + 0.5) / n)
        theta = math.pi * (1 + 5 ** 0.5) * i
        points.append((RADIUS * math.sin(phi) * math.cos(theta),
                       RADIUS * math.sin(phi) * math.sin(theta) * 0.72,
                       RADIUS * math.cos(phi)))
    return points


def project(p, yaw):
    x, y, z = p
    cy, sy = math.cos(yaw), math.sin(yaw)
    cx, sx = math.cos(TILT), math.sin(TILT)
    x1 = x * cy - z * sy
    z1 = x * sy + z * cy
    y1 = y * cx - z1 * sx
    z2 = y * sx + z1 * cx
    depth = z2 + CAM_DIST
    f = FOCAL / max(depth, 80)
    return W / 2 + x1 * f, H / 2 + y1 * f, f, depth


def anim(attr, values, extra=""):
    return (f'<animate attributeName="{attr}" dur="{DURATION}s" '
            f'repeatCount="indefinite" calcMode="linear" '
            f'values="{";".join(values)}"{extra}/>')


def build(repos):
    pts = sphere(len(repos))
    frames = [i * 2 * math.pi / FRAMES for i in range(FRAMES)]

    # Per-node keyframes.
    tracks = []
    for idx, repo in enumerate(repos):
        xs, ys, rs, ops = [], [], [], []
        for yaw in frames + [frames[0]]:
            px, py, f, depth = project(pts[idx], yaw)
            near = max(0.0, min(1.0, 1.35 - depth / (CAM_DIST * 1.75)))
            base = 5 + min(9, math.log10(max(repo.get("size", 1), 1) + 1) * 3.2)
            xs.append(f"{px:.1f}")
            ys.append(f"{py:.1f}")
            rs.append(f"{base * f:.2f}")
            ops.append(f"{0.30 + near * 0.70:.2f}")
        tracks.append({"repo": repo, "x": xs, "y": ys, "r": rs, "o": ops})

    # Edges join repositories sharing a language: the shape of the graph is
    # then a fact about the work, not decoration.
    edges = []
    for i in range(len(repos)):
        for j in range(i + 1, len(repos)):
            li, lj = repos[i].get("language"), repos[j].get("language")
            if li and li == lj:
                edges.append((i, j))

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="A rotating three-dimensional constellation of repositories">',
        '<defs>',
        f'<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{BG_TOP}"/>'
        f'<stop offset="1" stop-color="{BG_BOTTOM}"/></linearGradient>',
        '<filter id="glow" x="-60%" y="-60%" width="220%" height="220%">'
        '<feGaussianBlur stdDeviation="3.2" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>'
        '</filter>',
        '</defs>',
        f'<rect width="{W}" height="{H}" rx="10" fill="url(#bg)"/>',
    ]

    # Edges first, so nodes sit on top of them.
    for i, j in edges:
        a, b = tracks[i], tracks[j]
        out.append(
            f'<line stroke="{EDGE}" stroke-width="1">'
            + anim("x1", a["x"]) + anim("y1", a["y"])
            + anim("x2", b["x"]) + anim("y2", b["y"])
            + anim("opacity", [f"{min(float(p), float(q)) * 0.5:.2f}"
                               for p, q in zip(a["o"], b["o"])])
            + '</line>')

    for t in tracks:
        repo, colour = t["repo"], LANG_COLOUR.get(t["repo"].get("language"), LANG_COLOUR[None])
        out.append(
            f'<circle fill="{colour}" filter="url(#glow)">'
            + anim("cx", t["x"]) + anim("cy", t["y"])
            + anim("r", t["r"]) + anim("opacity", t["o"])
            + f'<title>{repo["name"]} — {repo.get("language") or "docs"}</title>'
            + '</circle>')
        label = repo["name"]
        if len(label) > 30:
            label = label[:29] + "…"
        out.append(
            f'<text font-family="ui-monospace,SFMono-Regular,Menlo,monospace" '
            f'font-size="11" fill="{INK}">'
            + anim("x", [f"{float(x) + float(r) + 6:.1f}"
                         for x, r in zip(t["x"], t["r"])])
            + anim("y", [f"{float(y) + 4:.1f}" for y in t["y"]])
            + anim("opacity", [f"{max(0.0, (float(o) - 0.55) * 2.1):.2f}"
                               for o in t["o"]])
            + f'{label}</text>')

    langs = {}
    for r in repos:
        if r.get("language"):
            langs[r["language"]] = langs.get(r["language"], 0) + 1
    legend = "   ".join(f"{k} {v}" for k, v in sorted(langs.items(), key=lambda kv: -kv[1]))
    out.append(f'<text x="24" y="34" font-family="ui-monospace,monospace" '
               f'font-size="12" fill="{ACCENT}" letter-spacing="1.6">'
               f'{len(repos)} REPOSITORIES</text>')
    out.append(f'<text x="24" y="{H - 22}" font-family="ui-monospace,monospace" '
               f'font-size="11" fill="{DIM}">{legend}   ·   edges join shared languages</text>')
    out.append('</svg>')
    return "".join(out)


if __name__ == "__main__":
    repos = load()
    svg = build(repos)
    Path("constellation.svg").write_text(svg, encoding="utf-8")
    print(f"wrote constellation.svg  {len(svg) / 1024:.0f} KB  "
          f"({len(repos)} nodes, {FRAMES} frames, {DURATION}s revolution)")
