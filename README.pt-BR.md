<p align="center"><img src="assets/demo.gif" alt="ARA 1142 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1142 logo" width="120"></p>

# ARA 1142 — Diário de Audição

**Sua audição, dia a dia — zumbido, clareza e minutos em ruído alto num diário privado, só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1142/actions/workflows/ci.yml/badge.svg)

> **Limites honestos — saúde:** é um diário de registro pessoal, **NÃO é aconselhamento médico nem diagnóstico**. Não substitui otorrino, fonoaudiólogo, audiologista nem audiometria. **Perda auditiva súbita: procure atendimento profissional com urgência, no mesmo dia. Zumbido persistente: procure um profissional.** As bandeiras abaixo são lembretes para conversar com um profissional, nunca diagnóstico.

## O que faz

ARA 1142 · Diário de Audição registra a evolução e os sintomas da audição (família ARA 11xx): cada entrada tem data, ouvido (`left`/`right`/`both`), zumbido 0–10, clareza 0–10, minutos em ruído alto e nota opcional. A análise ordena por data e calcula contagem, período em dias, médias de zumbido/clareza, tendência (2ª metade − 1ª metade), pior dia de zumbido, total de minutos em ruído alto e bandeiras-lembrete por código:

- `persistent_tinnitus` — zumbido ≥4 em ≥5 entradas, ou ≥7 em ≥3 entradas
- `sudden_clarity_drop` — queda de clareza ≥4 entre entradas consecutivas
- `frequent_loud` — `loud_minutes` ≥120 em ≥3 entradas

Cada bandeira mapeia para um código de recomendação (ex.: `urgent_care_same_day`, `see_professional_tinnitus`, `reduce_loud_exposure`); sem bandeiras, `keep_logging`.

- Grade de audiograma estilizada laranja escuro (frequência × intensidade) com marcadores X = esquerdo / O = direito e pontos da evolução — visualização do diário, não audiometria
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, zero dependências (só biblioteca padrão do Python)

## Interface

![ARA 1142](assets/print.png)

## Gráfico gerado pelo próprio código

![grafico](assets/grafico.svg)

## Demo (saída real, dados fictícios, data de referência 2026-12-17)

```text
$ ./bin/ara1142 demo --lang pt
ARA 1142 — Diário de Audição (demo, 2026-12-17)
- 2026-11-18  right  tinnitus    3/10  clarity    8/10  loud   30 min  quiet week
- 2026-12-08  right  tinnitus    7/10  clarity    3/10  loud  180 min  loud shift, muffled evening
- 2026-12-17  right  tinnitus    5/10  clarity    6/10  loud   15 min  reference day
10 entradas · período em dias 29 (2026-11-18..2026-12-17) · zumbido médio 5.0 · clareza média 6.3
tendência do zumbido +1.2 · tendência da clareza -1.8 · pior dia de zumbido 2026-12-08 (right, 7/10) · minutos em ruído alto 695
bandeiras: persistent_tinnitus, sudden_clarity_drop, frequent_loud
recomendações: see_professional_tinnitus, urgent_care_same_day, reduce_loud_exposure
Diário pessoal apenas — não é aconselhamento médico nem diagnóstico; não substitui otorrino, fonoaudiólogo, audiologista nem audiometria. Perda auditiva súbita: procure atendimento profissional com urgência, no mesmo dia. Zumbido persistente: procure um profissional. As bandeiras são lembretes para conversar com um profissional, não diagnóstico.
```

(Linhas intermediárias omitidas acima; rode para ver as 10.)

## Como rodar

```bash
./bin/ara1142 demo                          # demo determinística
./bin/ara1142 diary exemplo/diario.json     # analisa seu diário JSON ("diario" também funciona)
./bin/ara1142 demo --lang pt                # CLI em pt/es também
./bin/ara1142 grafico assets/grafico.svg    # regenera o gráfico
./bin/ara1142 serve                         # http://127.0.0.1:11420
./bin/ara1142 --version
make test                                   # testes unitários
make check                                  # testes + diff do gráfico + demo + exemplo
```

Formato de entrada: `{"entries": [{"date": "2026-12-17", "ear": "right", "tinnitus": 5, "clarity": 6, "loud_minutes": 15, "note": "reference day"}]}` — datas ISO válidas, `ear` é `left|right|both`, zumbido/clareza de 0–10, `loud_minutes` ≥ 0 e lista não vazia.

## API local (só 127.0.0.1:11420)

- `GET /api/health` → `{"ok": true, "agente": "ara1142", "porta": 11420}`
- `GET /api/demo` → análise do diário fictício da demo
- `POST /api/diary` com `{"entries": [...]}` → JSON da análise (400 com `{"error": ...}` se inválido)

## Testes

```bash
python3 -m unittest discover -s tests -v
```

Cobrem os números da demo, ordenação, tendências, cada regra de bandeira e seus limites, validação completa, gráfico determinístico, a página trilíngue (mesmo conjunto de chaves i18n em EN/PT/ES), os três READMEs, o arquivo de exemplo, a CLI e a API local.

## Privacidade

Local e privado por desenho: o servidor escuta só em `127.0.0.1:11420`, sem rede externa, sem CDN, sem telemetria e sem dependência além da biblioteca padrão do Python. Seu diário nunca sai da sua máquina.

## Limites honestos

- Diário pessoal, não aconselhamento médico, não diagnóstico, não audiometria; não substitui otorrino, fonoaudiólogo nem audiologista.
- Perda auditiva súbita é urgência: procure atendimento profissional no mesmo dia. Zumbido persistente merece consulta profissional.
- As notas são autorrelatadas (0–10) e a grade estilo audiograma é visualização estilizada dos seus registros, não medição de limiares auditivos.
- As bandeiras são regras simples de contagem sobre as entradas — lembretes para discutir com um profissional, com falsos positivos e negativos possíveis.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
