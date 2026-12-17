"""Core of ARA 1142 Hearing Diary: personal hearing-evolution/symptom diary.

This is a personal record-keeping diary only. It is NOT medical advice or a
diagnosis, and it does not replace an ENT doctor, speech therapist,
audiologist or a real audiometry test. Flags are reminders to talk to a
professional, never a diagnosis. Sudden hearing loss: seek professional
care urgently, the same day. Persistent tinnitus: see a professional.
"""
import datetime
from collections import Counter
from xml.sax.saxutils import escape

EARS = {"left", "right", "both"}

RECOMMENDATIONS = {
    "persistent_tinnitus": "see_professional_tinnitus",
    "sudden_clarity_drop": "urgent_care_same_day",
    "frequent_loud": "reduce_loud_exposure",
}

DISCLAIMER = {
    "en": ("Personal diary only — not medical advice or a diagnosis; it does not replace an ENT "
           "doctor, speech therapist, audiologist or audiometry. Sudden hearing loss: seek "
           "professional care urgently, the same day. Persistent tinnitus: see a professional. "
           "Flags are reminders to talk to a professional, not a diagnosis."),
    "pt": ("Diário pessoal apenas — não é aconselhamento médico nem diagnóstico; não substitui "
           "otorrino, fonoaudiólogo, audiologista nem audiometria. Perda auditiva súbita: procure "
           "atendimento profissional com urgência, no mesmo dia. Zumbido persistente: procure um "
           "profissional. As bandeiras são lembretes para conversar com um profissional, não diagnóstico."),
    "es": ("Solo un diario personal — no es consejo médico ni diagnóstico; no sustituye al "
           "otorrino, logopeda, audiólogo ni a la audiometría. Pérdida auditiva súbita: busca "
           "atención profesional con urgencia, el mismo día. Tinnitus persistente: acude a un "
           "profesional. Las alertas son recordatorios para hablar con un profesional, no un diagnóstico."),
}


def _num(value, field, lo, hi=None):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{field} must be a number")
    if value < lo or (hi is not None and value > hi):
        raise ValueError(f"{field} out of range: {value}")
    return value


def validate(entries):
    if not isinstance(entries, list) or not entries:
        raise ValueError("entries must be a non-empty list")
    normalized = []
    for i, e in enumerate(entries):
        if not isinstance(e, dict):
            raise ValueError(f"entry {i} must be an object")
        raw_date = e.get("date")
        if not isinstance(raw_date, str) or len(raw_date) != 10:
            raise ValueError(f"entry {i}: date must be ISO YYYY-MM-DD")
        try:
            day = datetime.date.fromisoformat(raw_date)
        except ValueError:
            raise ValueError(f"entry {i}: invalid date {raw_date!r}") from None
        if day.isoformat() != raw_date:
            raise ValueError(f"entry {i}: date must be ISO YYYY-MM-DD")
        ear = e.get("ear")
        if ear not in EARS:
            raise ValueError(f"entry {i}: ear must be left|right|both")
        tinnitus = _num(e.get("tinnitus"), "tinnitus", 0, 10)
        clarity = _num(e.get("clarity"), "clarity", 0, 10)
        loud = _num(e.get("loud_minutes"), "loud_minutes", 0)
        note = e.get("note", "")
        if note is None:
            note = ""
        if not isinstance(note, str):
            raise ValueError(f"entry {i}: note must be a string")
        normalized.append({"date": raw_date, "ear": ear, "tinnitus": tinnitus,
                           "clarity": clarity, "loud_minutes": loud, "note": note})
    return normalized


def _avg(values):
    return round(sum(values) / len(values), 2)


def analyze(entries):
    ordered = sorted(validate(entries), key=lambda e: e["date"])
    n = len(ordered)
    first = datetime.date.fromisoformat(ordered[0]["date"])
    last = datetime.date.fromisoformat(ordered[-1]["date"])
    tin = [float(e["tinnitus"]) for e in ordered]
    cla = [float(e["clarity"]) for e in ordered]
    if n == 1:
        tin_trend = cla_trend = 0.0
    else:
        half = n // 2
        tin_trend = round(_avg(tin[half:]) - _avg(tin[:half]), 2)
        cla_trend = round(_avg(cla[half:]) - _avg(cla[:half]), 2)
    worst = max(ordered, key=lambda e: float(e["tinnitus"]))
    drops = [round(cla[i - 1] - cla[i], 2) for i in range(1, n)]
    max_drop = max(drops) if drops else 0.0

    flags = []
    if sum(1 for t in tin if t >= 4) >= 5 or sum(1 for t in tin if t >= 7) >= 3:
        flags.append("persistent_tinnitus")
    if max_drop >= 4:
        flags.append("sudden_clarity_drop")
    if sum(1 for e in ordered if float(e["loud_minutes"]) >= 120) >= 3:
        flags.append("frequent_loud")
    recommendations = [RECOMMENDATIONS[f] for f in flags] or ["keep_logging"]

    total_loud = sum(float(e["loud_minutes"]) for e in ordered)
    return {
        "agent": "ara1142", "date": "2026-12-17", "count": n,
        "start": ordered[0]["date"], "end": ordered[-1]["date"],
        "period_days": (last - first).days,
        "avg_tinnitus": _avg(tin), "avg_clarity": _avg(cla),
        "tinnitus_trend": tin_trend, "clarity_trend": cla_trend,
        "worst_tinnitus_day": {"date": worst["date"], "ear": worst["ear"],
                               "tinnitus": worst["tinnitus"]},
        "total_loud_minutes": int(total_loud) if total_loud == int(total_loud) else round(total_loud, 2),
        "max_clarity_drop": max_drop,
        "by_ear": dict(sorted(Counter(e["ear"] for e in ordered).items())),
        "flags": flags, "recommendations": recommendations,
        "entries": ordered,
        "disclaimer": DISCLAIMER["en"],
    }


def demo_entries():
    """Deterministic fictional demo entries (reference date 2026-12-17)."""
    rows = [
        ("2026-11-18", "right", 3, 8, 30, "quiet week"),
        ("2026-11-21", "right", 4, 8, 150, "concert, earplugs late"),
        ("2026-11-25", "both", 5, 7, 45, "ringing after work"),
        ("2026-11-29", "left", 4, 7, 130, "workshop noise"),
        ("2026-12-02", "right", 6, 6, 60, "hard to follow calls"),
        ("2026-12-05", "both", 5, 7, 20, "rest day"),
        ("2026-12-08", "right", 7, 3, 180, "loud shift, muffled evening"),
        ("2026-12-11", "right", 6, 5, 40, "clarity partly back"),
        ("2026-12-14", "both", 5, 6, 25, "tv volume up a notch"),
        ("2026-12-17", "right", 5, 6, 15, "reference day"),
    ]
    return [{"date": d, "ear": ear, "tinnitus": t, "clarity": c,
             "loud_minutes": loud, "note": note}
            for d, ear, t, c, loud, note in rows]


def chart_svg(entries):
    """Deterministic audiogram-style chart: frequency x intensity grid with
    X (left) / O (right) markers per diary entry, plus clarity points.
    Stylized diary visualization only — not an audiogram/audiometry."""
    s = analyze(entries)
    ordered = s["entries"]
    freqs = [250, 500, 1000, 2000, 4000, 8000]
    x0, x1, y0, y1 = 90, 830, 90, 400  # grid: intensity -10..90 dB top->bottom
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 500" role="img" '
           'aria-label="ARA 1142 hearing diary chart (stylized, not audiometry)">',
           '<rect width="880" height="500" fill="#160a04"/>',
           '<text x="40" y="44" font-family="monospace" font-size="23" font-weight="700" '
           'fill="#fff7ed">ARA 1142 — Hearing diary (stylized audiogram grid)</text>',
           '<text x="40" y="68" font-family="monospace" font-size="13" fill="#fdba74">'
           'Personal diary visualization only — not audiometry, not a diagnosis.</text>']
    for i, f in enumerate(freqs):
        x = x0 + i * (x1 - x0) / (len(freqs) - 1)
        out.append(f'<line x1="{x:.1f}" y1="{y0}" x2="{x:.1f}" y2="{y1}" stroke="#7c2d12" stroke-width="1"/>')
        label = f"{f // 1000}k" if f >= 1000 else str(f)
        out.append(f'<text x="{x - 14:.1f}" y="{y0 - 8}" font-family="monospace" font-size="13" fill="#fdba74">{label} Hz</text>')
    for db in range(-10, 100, 10):
        y = y0 + (db + 10) / 100 * (y1 - y0)
        out.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="#431407" stroke-width="1"/>')
        out.append(f'<text x="{x0 - 42}" y="{y + 4:.1f}" font-family="monospace" font-size="12" fill="#fdba74">{db}</text>')
    out.append(f'<text x="{x0 - 78}" y="{y0 - 8}" font-family="monospace" font-size="12" fill="#fdba74">dB</text>')
    n = len(ordered)
    pts = []
    for i, e in enumerate(ordered):
        x = x0 + (i / max(n - 1, 1)) * (x1 - x0)
        # tinnitus 0..10 mapped onto the intensity axis (0..90 dB stylized)
        y = y0 + (float(e["tinnitus"]) * 9 + 10) / 100 * (y1 - y0)
        pts.append((x, y, e))
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y, _ in pts)
    out.append(f'<polyline points="{line}" fill="none" stroke="#f59e0b" stroke-width="3" '
               'stroke-linejoin="round" opacity="0.75"/>')
    for x, y, e in pts:
        if e["ear"] in ("left", "both"):
            out.append(f'<path d="M{x - 8:.1f} {y - 8:.1f} L{x + 8:.1f} {y + 8:.1f} '
                       f'M{x + 8:.1f} {y - 8:.1f} L{x - 8:.1f} {y + 8:.1f}" '
                       'stroke="#fb923c" stroke-width="3.5" stroke-linecap="round"/>')
        if e["ear"] in ("right", "both"):
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="none" '
                       'stroke="#fbbf24" stroke-width="3.5"/>')
        out.append(f'<text x="{x - 26:.1f}" y="{y1 + 24}" font-family="monospace" '
                   f'font-size="11" fill="#ffedd5">{escape(e["date"][5:])}</text>')
    out.append('<text x="40" y="468" font-family="monospace" font-size="14" fill="#ffedd5">'
               f'X = left · O = right · {s["count"]} entries · avg tinnitus {s["avg_tinnitus"]} · '
               f'avg clarity {s["avg_clarity"]} · loud {s["total_loud_minutes"]} min</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
