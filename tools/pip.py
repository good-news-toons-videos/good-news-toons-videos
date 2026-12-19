"""Pip — recurring video mascot. Pure-SVG, drawn in code, any size, any frame."""
import math

ORANGE, BELLY, INK = "#FF8A3D", "#FFE3C4", "#2B1D14"
LEAF, CHEEK, WHITE = "#3DBE6E", "#FF5C7A", "#FFFFFF"
SW = 5  # outline width

def _arm(sx, sy, angle):
    return (f'<g transform="translate({sx},{sy}) rotate({angle})">'
            f'<rect x="-9" y="-10" width="58" height="20" rx="10" fill="{ORANGE}" '
            f'stroke="{INK}" stroke-width="{SW}"/></g>')

def _eye(cx, cy, look, closed=False, wide=False):
    if closed:
        return (f'<path d="M{cx-12},{cy+2} Q{cx},{cy-10} {cx+12},{cy+2}" fill="none" '
                f'stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>')
    rx, ry = (16, 20) if wide else (14, 17)
    px, py = cx + look[0] * 5, cy + look[1] * 6
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{WHITE}" stroke="{INK}" stroke-width="{SW}"/>'
            f'<circle cx="{px}" cy="{py+2}" r="{7 if wide else 8}" fill="{INK}"/>'
            f'<circle cx="{px+3}" cy="{py-2}" r="3" fill="{WHITE}"/>')

def _blink_eye(cx, cy):
    return (f'<path d="M{cx-12},{cy} L{cx+12},{cy}" stroke="{INK}" '
            f'stroke-width="{SW}" stroke-linecap="round"/>')

def _mouth(expr, talk_open):
    s = f'stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"'
    if expr == "happy":
        return f'<path d="M88,141 Q100,155 112,141" fill="none" {s}/>'
    if expr == "excited":
        return (f'<path d="M84,139 Q100,139 116,139 Q114,164 100,164 Q86,164 84,139 Z" fill="{INK}" {s}/>'
                f'<ellipse cx="100" cy="157" rx="8" ry="5" fill="{CHEEK}"/>')
    if expr == "surprised":
        return f'<ellipse cx="100" cy="149" rx="8" ry="10" fill="{INK}"/>'
    if expr == "thinking":
        return f'<path d="M90,148 Q100,144 112,146" fill="none" {s}/>'
    if expr == "wink":
        return f'<path d="M86,140 Q100,158 114,140" fill="none" {s}/>'
    if expr == "sad":
        return f'<path d="M89,152 Q100,140 111,152" fill="none" {s}/>'
    if expr == "talk":
        h = 3 + 14 * max(0.0, min(1.0, talk_open))
        return f'<ellipse cx="100" cy="146" rx="11" ry="{h/2+2}" fill="{INK}"/>'
    return ""

def _arms(pose, wave):
    L, R = (46, 152), (154, 152)
    w = math.sin(wave * 2 * math.pi) * 22
    angles = {
        "rest":  (125, 55),
        "wave":  (125, -60 + w),
        "point": (125, -5),
        "cheer": (-125, -55),
        "shrug": (165, 15),
    }.get(pose, (125, 55))
    return _arm(*L, angles[0]) + _arm(*R, angles[1])

def pip_svg(x, y, scale=1.0, expression="happy", pose="rest", look=(0, 0),
            blink=False, wave=0.0, squash=1.0, flip=False, talk_open=0.5):
    if expression == "thinking" and look == (0, 0):
        look = (-0.7, -0.8)
    sx = scale / math.sqrt(squash) * (-1 if flip else 1)
    sy = scale * squash
    wide = expression in ("surprised", "excited")
    if blink:
        eyes = _blink_eye(78, 116) + _blink_eye(122, 116)
    else:
        eyes = (_eye(78, 116, look, closed=(expression == "wink"), wide=wide)
                + _eye(122, 116, look, wide=wide))
    brows = ""
    if expression == "thinking":
        brows = (f'<path d="M66,92 Q78,80 90,90" fill="none" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
                 f'<path d="M112,96 L134,96" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>')
    if expression == "sad":
        brows = (f'<path d="M68,96 L88,90" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>'
                 f'<path d="M112,90 L132,96" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round"/>')
    o = f'stroke="{INK}" stroke-width="{SW}"'
    body = (
        f'<ellipse cx="100" cy="252" rx="{56/max(squash,0.6)}" ry="8" fill="{INK}" opacity="0.15"/>'
        f'<path d="M100,72 Q98,52 104,38" fill="none" stroke="{INK}" stroke-width="{SW+1}" stroke-linecap="round"/>'
        f'<path d="M104,40 Q122,22 138,32 Q124,50 104,40 Z" fill="{LEAF}" {o} stroke-linejoin="round"/>'
        f'<path d="M102,48 Q86,32 72,42 Q86,58 102,48 Z" fill="{LEAF}" {o} stroke-linejoin="round"/>'
        f'<ellipse cx="76" cy="240" rx="20" ry="11" fill="{ORANGE}" {o}/>'
        f'<ellipse cx="124" cy="240" rx="20" ry="11" fill="{ORANGE}" {o}/>'
        + _arms(pose, wave) +
        f'<rect x="38" y="68" width="124" height="168" rx="62" fill="{ORANGE}" {o}/>'
        f'<ellipse cx="100" cy="190" rx="40" ry="34" fill="{BELLY}"/>'
        f'<ellipse cx="60" cy="140" rx="11" ry="7" fill="{CHEEK}" opacity="0.55"/>'
        f'<ellipse cx="140" cy="140" rx="11" ry="7" fill="{CHEEK}" opacity="0.55"/>'
        + eyes + brows + _mouth(expression, talk_open)
    )
    return (f'<g transform="translate({x},{y}) scale({sx},{sy}) translate(-100,-250)">'
            f'{body}</g>')

def blink_at(t, every=3.2, length=0.12):
    """True during a blink; t = seconds since scene start."""
    return (t % every) < length

def hop(t, period=0.6, height=40):
    """(y_offset, squash) for a looping hop."""
    p = (t % period) / period
    y = -height * math.sin(math.pi * p)
    sq = 0.86 if p < 0.08 or p > 0.94 else (1.1 if 0.2 < p < 0.8 else 1.0)
    return y, sq
