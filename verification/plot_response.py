"""Regenerate the two predicted timing curves as a standalone SVG."""

from pathlib import Path

from check_rydberg_phase import make_pulse, prediction, zero


def render():
    colors = ("#006d72", "#a34518")
    names = ("Phase only", "Echoed")
    pulses = [make_pulse("phase-only"), make_pulse("echoed")]
    roots = [zero(p) for p in pulses]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="430" '
             'viewBox="0 0 900 430" role="img" aria-labelledby="title desc">',
             '<title id="title">Four-atom phase slope versus start delay</title>',
             '<desc id="desc">A phase-only pulse has a crossing at 16.08 percent delay. '
             'An echoed pulse has a crossing at 26.37 percent. Both curves are model '
             'predictions, with positive slopes at simultaneous start.</desc>',
             '<rect x="0" y="0" width="900" height="430" fill="#f7f9fb" rx="12"/>',
             '<g font-family="system-ui, sans-serif" fill="#172f49">']

    def x(t):
        return 83+772*t

    def y(value):
        return 257-580*value

    def label(u, v, words, size=16, weight=400, anchor="start", color="#15324c"):
        parts.append(f'<text x="{u:.2f}" y="{v:.2f}" font-size="{size}" '
                     f'font-weight="{weight}" text-anchor="{anchor}" '
                     f'fill="{color}">{words}</text>')

    def line(x1, y1, x2, y2, color, width=1, style=""):
        parts.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
                     f'stroke="{color}" stroke-width="{width}"{style}/>')

    label(28, 37, "Four-atom phase slope", 22, 700)
    label(28, 60, "C(τ) in inverse Rabi units", 15, 400, color="#456277")
    dashed = ' stroke-dasharray="9 5"'
    for n, (p, color, name) in enumerate(zip(pulses, colors, names)):
        u = 464+218*n
        line(u, 34, u+37, 34, color, 4, dashed if n else "")
        label(u+48, 40, name, 18, 600, color=color)
    for k in range(-1, 4):
        v = y(k/10)
        line(x(0), v, x(1), v, "#8b9ca6" if k == 0 else "#dbe3e8", 1.5 if not k else 1)
        label(67, v+5, f"{k/10:.1f}".replace("-", "−"), 15, anchor="end")
    for k in range(6):
        u = x(k/5)
        line(u, y(.3), u, 350, "#dbe3e8")
        label(u, 375, str(20*k)+"%", anchor="middle")
    label(469, 410, "Start delay as a fraction of one gate duration", 18, 600, "middle")
    for index, (p, color, root) in enumerate(zip(pulses, colors, roots)):
        sample = sorted({i/240 for i in range(241)} | {root})
        curve = " ".join(f"{x(t):.2f},{y(prediction(p,t)):.2f}" for t in sample)
        style = dashed if index else ""
        parts.append(f'<polyline fill="none" stroke="{color}" stroke-width="3.4" '
                     f'stroke-linejoin="round" points="{curve}"{style}/>')
    for index, (color, root) in enumerate(zip(colors, roots)):
        u, v = x(root), y(0)
        offset = 44 if index else -25
        line(u, v, u+offset, v-62 if index else v+21, color, 1.5)
        label(u+offset, v-71 if index else v+42, f"{root:.2%}", 18, 700,
              "middle", color)
        parts.append(f'<circle cx="{u:.2f}" cy="{v:.2f}" r="5" '
                     f'fill="{color}" stroke="white" stroke-width="1.5"/>')
    parts.append('</g></svg>')
    return "\n".join(parts)+"\n"


if __name__ == "__main__":
    path = Path(__file__).with_name("response.svg")
    path.write_text(render(), encoding="utf-8")
