import argparse, json, sys
from .core import DISCLAIMER, analyze, chart_svg, demo_entries
from .server import serve

TITLES = {"en": "ARA 1142 — Hearing Diary (demo, 2026-12-17)",
          "pt": "ARA 1142 — Diário de Audição (demo, 2026-12-17)",
          "es": "ARA 1142 — Diario de Audición (demo, 2026-12-17)"}
LABELS = {
    "en": ("entries", "period days", "avg tinnitus", "avg clarity", "tinnitus trend",
           "clarity trend", "worst tinnitus day", "loud minutes total", "flags", "recommendations"),
    "pt": ("entradas", "período em dias", "zumbido médio", "clareza média", "tendência do zumbido",
           "tendência da clareza", "pior dia de zumbido", "minutos em ruído alto", "bandeiras", "recomendações"),
    "es": ("entradas", "período en días", "tinnitus medio", "claridad media", "tendencia del tinnitus",
           "tendencia de la claridad", "peor día de tinnitus", "minutos de ruido fuerte", "alertas", "recomendaciones"),
}


def show(summary, lang="en"):
    lang = lang if lang in TITLES else "en"
    lab = LABELS[lang]
    print(TITLES[lang])
    for e in summary["entries"]:
        print(f"- {e['date']}  {e['ear']:<5}  tinnitus {e['tinnitus']:>4}/10  "
              f"clarity {e['clarity']:>4}/10  loud {e['loud_minutes']:>4} min  {e['note']}")
    w = summary["worst_tinnitus_day"]
    print(f"{summary['count']} {lab[0]} · {lab[1]} {summary['period_days']} "
          f"({summary['start']}..{summary['end']}) · {lab[2]} {summary['avg_tinnitus']} · "
          f"{lab[3]} {summary['avg_clarity']}")
    print(f"{lab[4]} {summary['tinnitus_trend']:+} · {lab[5]} {summary['clarity_trend']:+} · "
          f"{lab[6]} {w['date']} ({w['ear']}, {w['tinnitus']}/10) · {lab[7]} {summary['total_loud_minutes']}")
    print(f"{lab[8]}: {', '.join(summary['flags']) or '-'}")
    print(f"{lab[9]}: {', '.join(summary['recommendations'])}")
    print(DISCLAIMER[lang])


def _entries_from(data):
    if isinstance(data, dict):
        return data["entries"]
    return data


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1142 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1142")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "diary", "diario", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            show(analyze(demo_entries()), a.lang); return 0
        if a.cmd in ("diary", "diario"):
            if not a.arg:
                print("usage: ara1142 diary exemplo/diario.json", file=sys.stderr); return 2
            with open(a.arg, encoding="utf-8") as f:
                data = json.load(f)
            show(analyze(_entries_from(data)), a.lang); return 0
        if a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg(demo_entries()))
            print("wrote", out); return 0
        if a.cmd == "serve":
            serve(); return 0
    except (ValueError, KeyError, OSError) as e:
        print(f"error: {e}", file=sys.stderr); return 1
    return 2
