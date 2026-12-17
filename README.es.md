<p align="center"><img src="assets/demo.gif" alt="ARA 1142 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1142 logo" width="120"></p>

# ARA 1142 — Diario de Audición

**Tu audición, día a día — tinnitus, claridad y minutos de ruido fuerte en un diario privado, solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1142/actions/workflows/ci.yml/badge.svg)

> **Límites honestos — salud:** es un diario de registro personal, **NO es consejo médico ni diagnóstico**. No sustituye al otorrino, logopeda, audiólogo ni a la audiometría. **Pérdida auditiva súbita: busca atención profesional con urgencia, el mismo día. Tinnitus persistente: acude a un profesional.** Las alertas siguientes son recordatorios para hablar con un profesional, nunca un diagnóstico.

## Qué hace

ARA 1142 · Diario de Audición registra la evolución y los síntomas de la audición (familia ARA 11xx): cada entrada tiene fecha, oído (`left`/`right`/`both`), tinnitus 0–10, claridad 0–10, minutos de ruido fuerte y nota opcional. El análisis ordena por fecha y calcula cantidad, período en días, medias de tinnitus/claridad, tendencia (2ª mitad − 1ª mitad), peor día de tinnitus, total de minutos de ruido fuerte y alertas recordatorio por código:

- `persistent_tinnitus` — tinnitus ≥4 en ≥5 entradas, o ≥7 en ≥3 entradas
- `sudden_clarity_drop` — caída de claridad ≥4 entre entradas consecutivas
- `frequent_loud` — `loud_minutes` ≥120 en ≥3 entradas

Cada alerta se asigna a un código de recomendación (p. ej. `urgent_care_same_day`, `see_professional_tinnitus`, `reduce_loud_exposure`); sin alertas, `keep_logging`.

- Cuadrícula de audiograma estilizada naranja oscuro (frecuencia × intensidad) con marcadores X = izquierdo / O = derecho y puntos de la evolución — visualización del diario, no audiometría
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinística sin conexión, cero dependencias (solo biblioteca estándar de Python)

## Interfaz

![ARA 1142](assets/print.png)

## Gráfico generado por el propio código

![grafico](assets/grafico.svg)

## Demo (salida real, datos ficticios, fecha de referencia 2026-12-17)

```text
$ ./bin/ara1142 demo --lang es
ARA 1142 — Diario de Audición (demo, 2026-12-17)
- 2026-11-18  right  tinnitus    3/10  clarity    8/10  loud   30 min  quiet week
- 2026-12-08  right  tinnitus    7/10  clarity    3/10  loud  180 min  loud shift, muffled evening
- 2026-12-17  right  tinnitus    5/10  clarity    6/10  loud   15 min  reference day
10 entradas · período en días 29 (2026-11-18..2026-12-17) · tinnitus medio 5.0 · claridad media 6.3
tendencia del tinnitus +1.2 · tendencia de la claridad -1.8 · peor día de tinnitus 2026-12-08 (right, 7/10) · minutos de ruido fuerte 695
alertas: persistent_tinnitus, sudden_clarity_drop, frequent_loud
recomendaciones: see_professional_tinnitus, urgent_care_same_day, reduce_loud_exposure
Solo un diario personal — no es consejo médico ni diagnóstico; no sustituye al otorrino, logopeda, audiólogo ni a la audiometría. Pérdida auditiva súbita: busca atención profesional con urgencia, el mismo día. Tinnitus persistente: acude a un profesional. Las alertas son recordatorios para hablar con un profesional, no un diagnóstico.
```

(Líneas intermedias omitidas arriba; ejecútalo para ver las 10.)

## Cómo ejecutar

```bash
./bin/ara1142 demo                          # demo determinística
./bin/ara1142 diary exemplo/diario.json     # analiza tu diario JSON ("diario" también funciona)
./bin/ara1142 demo --lang es                # CLI también en pt/es
./bin/ara1142 grafico assets/grafico.svg    # regenera el gráfico
./bin/ara1142 serve                         # http://127.0.0.1:11420
./bin/ara1142 --version
make test                                   # pruebas unitarias
make check                                  # pruebas + diff del gráfico + demo + ejemplo
```

Formato de entrada: `{"entries": [{"date": "2026-12-17", "ear": "right", "tinnitus": 5, "clarity": 6, "loud_minutes": 15, "note": "reference day"}]}` — fechas ISO válidas, `ear` es `left|right|both`, tinnitus/claridad 0–10, `loud_minutes` ≥ 0 y lista no vacía.

## API local (solo 127.0.0.1:11420)

- `GET /api/health` → `{"ok": true, "agente": "ara1142", "porta": 11420}`
- `GET /api/demo` → análisis del diario ficticio de la demo
- `POST /api/diary` con `{"entries": [...]}` → JSON del análisis (400 con `{"error": ...}` si no es válido)

## Pruebas

```bash
python3 -m unittest discover -s tests -v
```

Cubren los números de la demo, el orden, las tendencias, cada regla de alerta y sus límites, la validación completa, el gráfico determinístico, la página trilingüe (mismo conjunto de claves i18n en EN/PT/ES), los tres README, el archivo de ejemplo, la CLI y la API local.

## Privacidad

Local y privado por diseño: el servidor escucha solo en `127.0.0.1:11420`, sin red externa, sin CDN, sin telemetría y sin dependencias más allá de la biblioteca estándar de Python. Tu diario nunca sale de tu máquina.

## Límites honestos

- Diario personal, no consejo médico, no diagnóstico, no audiometría; no sustituye al otorrino, logopeda ni audiólogo.
- La pérdida auditiva súbita es una urgencia: busca atención profesional el mismo día. El tinnitus persistente merece una visita profesional.
- Las puntuaciones son autorreportadas (0–10) y la cuadrícula estilo audiograma es una visualización estilizada de tus registros, no una medición de umbrales auditivos.
- Las alertas son reglas simples de conteo sobre las entradas — recordatorios para hablar con un profesional, con posibles falsos positivos y negativos.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Véase [LICENSE](LICENSE).
