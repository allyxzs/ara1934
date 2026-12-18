<p align="center"><img src="assets/demo.gif" alt="ARA 1934 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1934 logo" width="120"></p>

# ARA 1934 — Guia de Secagem e Desidratação

**Frutas, ervas e jerky secos com rendimento e segurança honestos — uma grade só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1934/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1934 planeja um lote do desidratador por alimento (maçã, manga, tomate, ervas, jerky de carne e mais): rendimento seco pela umidade típica, tempo ajustado por espessura da fatia e temperatura, umidade-alvo, notas de condicionamento e armazenamento, e avisos de segurança quando a temperatura sai da faixa recomendada.

- Interface escura premium única: bandejas de secagem empilhadas
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo offline determinística, gráfico SVG do próprio código
- Rendimento e tempo por alimento, espessura e temperatura
- Avisos de faixa segura e letalidade do jerky

## Interface

![ARA 1934](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1934 demo
./bin/ara1934 dry exemplo/secagem.json
./bin/ara1934 grafico assets/grafico.svg
./bin/ara1934 serve   # http://127.0.0.1:19340
make check
```

## Demo determinística

```text
ARA 1934 — Drying and Dehydrating Guide (demo, 2026-12-18)
mango · 1000 g fresh -> 207 g dried (20.7%) · 9.5 h at 57 C
Food · mango             1000 g fresh     ripe but firm; 5 mm cheeks, no added sugar needed
Dried yield              207 g            21% of fresh weight
Water removed            793 g            fresh moisture 83% → target 18%
Drying time              9.5 h            5 mm slices at 57 C (recommended 52-60 C)
Doneness check           cool, then bend  no moist spots; leathery for fruit, crackly for herbs
Storage                  sealed jar, dark condition 7 days first; label with the date
! Estimate only: condition dried food in a sealed jar for a week, shake daily, discard anything moldy or off-smelling. Does not replace official food-safety guidance.
```

## Exemplo de entrada

[`exemplo/secagem.json`](exemplo/secagem.json) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1934","porta":19340}` — verificação de saúde |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/dry` | análise principal (corpo JSON) |

## Testes

```bash
make check
```

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:19340`, sem rede externa, sem CDN, sem telemetria. Seus dados nunca saem da sua máquina.

## Limites honestos

Nota de segurança alimentar: tempos e rendimentos são estimativas. Jerky exige etapa de letalidade (aquecer a carne a 71 °C) e manuseio correto; alimento seco mofado ou com cheiro estranho deve ser descartado. Este guia não substitui orientação oficial de segurança alimentar (ex.: USDA / extensão local).

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
