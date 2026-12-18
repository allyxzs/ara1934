<p align="center"><img src="assets/demo.gif" alt="ARA 1934 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1934 logo" width="120"></p>

# ARA 1934 — Guía de Secado y Deshidratación

**Frutas, hierbas y jerky secos con rendimiento y seguridad honestos — una rejilla solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1934/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1934 planifica un lote del deshidratador por alimento (manzana, mango, tomate, hierbas, jerky de res y más): rendimiento seco por humedad típica, tiempo ajustado por grosor de la rebanada y temperatura, humedad objetivo, notas de acondicionamiento y almacenamiento, y avisos de seguridad cuando la temperatura sale del rango recomendado.

- Interfaz oscura premium única: bandejas de secado apiladas
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo sin conexión determinista, gráfico SVG del propio código
- Rendimiento y tiempo por alimento, grosor y temperatura
- Avisos de rango seguro y letalidad del jerky

## Interfaz

![ARA 1934](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1934 demo
./bin/ara1934 dry exemplo/secagem.json
./bin/ara1934 grafico assets/grafico.svg
./bin/ara1934 serve   # http://127.0.0.1:19340
make check
```

## Demo determinista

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

## Ejemplo de entrada

[`exemplo/secagem.json`](exemplo/secagem.json) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1934","porta":19340}` — comprobación de salud |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/dry` | análisis principal (cuerpo JSON) |

## Pruebas

```bash
make check
```

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1:19340`, sin red externa, sin CDN, sin telemetría. Tus datos nunca salen de tu máquina.

## Límites honestos

Nota de seguridad alimentaria: tiempos y rendimientos son estimaciones. El jerky necesita un paso de letalidad (calentar la carne a 71 °C) y manipulación correcta; el alimento seco con moho u olor extraño debe desecharse. Esta guía no sustituye la guía oficial de seguridad alimentaria (p. ej. USDA / extensión local).

## Licencia

MIT — Copyright (c) 2026 allyxzs. Ver [LICENSE](LICENSE).
