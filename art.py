# -*- coding: utf-8 -*-
"""Line drawings for businessexit.eu: amber on dark, journey motifs."""

A = "#e0a44a"
L = "#2a2f39"
T = "#ece9e3"
D = "#9aa1ab"
S = "#8fb59b"


def _svg(vb, body):
    return '<svg viewBox="%s" xmlns="http://www.w3.org/2000/svg" role="img">%s</svg>' % (vb, body)


def _t(x, y, s, size=11, fill=D, anchor="middle"):
    return ('<text x="%s" y="%s" text-anchor="%s" font-size="%s" fill="%s" '
            'font-family="Georgia,serif">%s</text>' % (x, y, anchor, size, fill, s))


def road():
    stages = ["Doubt", "Ready", "Value", "Market", "Talks", "Offer", "Check", "Sign", "Hand over"]
    b = ''
    x = 40
    for i, s in enumerate(stages):
        b += f'<circle cx="{x}" cy="60" r="7" fill="none" stroke="{A}" stroke-width="1.6"/>'
        if i in (0, len(stages) - 1):
            b += f'<circle cx="{x}" cy="60" r="3" fill="{A}"/>'
        b += _t(x, 88, s, size=10)
        if i < len(stages) - 1:
            b += f'<line x1="{x+9}" y1="60" x2="{x+53}" y2="60" stroke="{L}" stroke-width="2"/>'
        x += 62
    return _svg("0 0 600 110", b)


def hourglass():
    b = f'''
<path d="M180 30 h240 l-95 100 95 100 h-240 l95 -100 z" fill="none" stroke="{A}" stroke-width="2"/>
<path d="M215 55 h170 l-85 72 z" fill="{A}" opacity=".22"/>
<path d="M240 205 h120 l-60 -50 z" fill="{A}" opacity=".5"/>
{_t(300, 252, "time is the one thing a seller cannot add later", size=11)}
'''
    return _svg("0 0 600 265", b)


def scales():
    b = f'''
<line x1="300" y1="40" x2="300" y2="200" stroke="{L}" stroke-width="3"/>
<line x1="150" y1="70" x2="450" y2="70" stroke="{A}" stroke-width="2"/>
<path d="M150 70 v40" stroke="{L}" stroke-width="1.5"/>
<path d="M450 70 v70" stroke="{L}" stroke-width="1.5"/>
<rect x="100" y="110" width="100" height="34" fill="none" stroke="{T}" stroke-width="1.4"/>
{_t(150, 132, "certainty now", size=11, fill=T)}
<rect x="400" y="140" width="100" height="34" fill="none" stroke="{S}" stroke-width="1.4"/>
{_t(450, 162, "more later", size=11, fill=S)}
<line x1="200" y1="200" x2="400" y2="200" stroke="{L}" stroke-width="3"/>
'''
    return _svg("0 0 600 220", b)


def doors():
    labels = ["Sell in full", "Sell a part", "Bring in a manager", "Keep going"]
    b = ''
    x = 40
    for i, lab in enumerate(labels):
        col = A if i == 0 else L
        b += f'<rect x="{x}" y="40" width="110" height="130" rx="4" fill="none" stroke="{col}" stroke-width="2"/>'
        b += f'<circle cx="{x+92}" cy="108" r="4" fill="{col}"/>'
        b += _t(x + 55, 190, lab, size=10)
        x += 140
    return _svg("0 0 600 205", b)


def bridge_years():
    b = f'<line x1="50" y1="170" x2="560" y2="170" stroke="{L}" stroke-width="2"/>'
    heights = [(90, 110), (210, 60), (330, 45), (450, 30)]
    labels = ["at closing", "year one", "year two", "year three"]
    for (x, h), lab in zip(heights, labels):
        col = A if h > 100 else S
        b += f'<rect x="{x}" y="{170-h}" width="90" height="{h}" fill="none" stroke="{col}" stroke-width="2"/>'
        b += _t(x + 45, 190, lab, size=10)
    b += _t(305, 30, "how the consideration is spread over time", size=11)
    return _svg("0 0 600 205", b)


def circle_life():
    b = f'''
<circle cx="300" cy="120" r="86" fill="none" stroke="{L}" stroke-width="2"/>
<path d="M300 34 A86 86 0 0 1 386 120" fill="none" stroke="{A}" stroke-width="3"/>
{_t(300, 116, "build", size=13, fill=T)}
{_t(300, 142, "run, sell, begin again", size=11)}
<circle cx="300" cy="34" r="5" fill="{A}"/>
<circle cx="386" cy="120" r="5" fill="{A}"/>
<circle cx="300" cy="206" r="5" fill="{L}"/>
<circle cx="214" cy="120" r="5" fill="{L}"/>
'''
    return _svg("0 0 600 240", b)


def rooms():
    names = ["Owner", "Adviser", "Buyer", "Lawyer", "Accountant"]
    b = ''
    import math
    for i, n in enumerate(names):
        ang = -math.pi / 2 + i * (2 * math.pi / len(names))
        x = 300 + 130 * math.cos(ang)
        y = 120 + 78 * math.sin(ang)
        b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="30" fill="none" stroke="{A if n=="Owner" else L}" stroke-width="1.8"/>'
        b += _t(x, y + 4, n, size=10, fill=(T if n == "Owner" else D))
    b += _t(300, 232, "everyone in the process, and who answers to whom", size=11)
    return _svg("0 0 600 245", b)


def signature():
    b = f'''
<rect x="120" y="30" width="360" height="150" rx="3" fill="none" stroke="{L}" stroke-width="2"/>
<line x1="150" y1="70" x2="450" y2="70" stroke="{L}" stroke-width="1"/>
<line x1="150" y1="92" x2="420" y2="92" stroke="{L}" stroke-width="1"/>
<line x1="150" y1="114" x2="440" y2="114" stroke="{L}" stroke-width="1"/>
<path d="M170 158 c 20 -22 34 12 52 -6 c 16 -16 30 10 48 -8" fill="none" stroke="{A}" stroke-width="2.4" stroke-linecap="round"/>
{_t(300, 200, "signing is a moment; completing is a process", size=11)}
'''
    return _svg("0 0 600 215", b)


FIGS = {"road": road, "hourglass": hourglass, "scales": scales, "doors": doors,
        "years": bridge_years, "circle": circle_life, "rooms": rooms, "signature": signature}


def art(name, caption=""):
    f = FIGS.get(name)
    if not f:
        return ""
    cap = "<figcaption>%s</figcaption>" % caption if caption else ""
    return '<figure class="art">%s%s</figure>' % (f(), cap)
