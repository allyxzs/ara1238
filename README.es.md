# ARA 1238 · Asistente de Mantenimiento

[English](README.md) · [Português](README.pt-BR.md) · **Español**

![ARA 1238 Asistente de Mantenimiento demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1238 logo" width="96" align="left">

**Asistente morado neón que convierte tareas repetitivas de mantenimiento en un tablero programado de órdenes de trabajo: recurrencias expandidas, duplicados eliminados, carga por especialidad — privado y sin conexión.**

<br clear="left">

![Página trilingüe](assets/print.png)

## Qué hace

- **Expansión de recurrencias** — las tareas repetitivas se vuelven órdenes fechadas dentro del horizonte, duplicados eliminados automáticamente.
- **Tablero de prioridades** — señales de atrasada y vence pronto, ordenado por día y prioridad, con carga en minutos por especialidad.
- **UI morada neón en tablero** — tarjetas de órdenes e interfaz trilingüe (EN por defecto, PT, ES).

![Gráfico generado por el agente](assets/grafico.svg)

## Ejemplo real (demo determinista)

```console
$ ./bin/ara1238 demo
ARA 1238 · Maintenance Assistant — demo (fictional tasks, 2026-12-17)
Tasks: 7 · Work orders: 15 · Planned: 715 min · Overdue: 2 · Urgent: 5 · Duplicates removed: 4
  day  -2  WO-06  P5  Test mixer interlock             Elec  60 min  overdue
  day  -1  WO-01  P4  Lubricate press bearings         Lube  45 min  overdue
  day   0  WO-05  P2  Clean lathe coolant filter       Mech  30 min  due-soon
  day   1  WO-02  P5  Inspect crane cables             Insp  90 min  due-soon
  day   2  WO-04  P3  Check pump seals                 Mech  40 min  due-soon
  day   3  WO-03  P3  Replace oven thermocouple        Elec  120 min  scheduled
  day   4  WO-05  P2  Clean lathe coolant filter       Mech  30 min  scheduled
  day   4  WO-07  P2  Grease conveyor chain            Lube  35 min  scheduled
  day   6  WO-01  P4  Lubricate press bearings         Lube  45 min  scheduled
  day   7  WO-04  P3  Check pump seals                 Mech  40 min  scheduled
  day   8  WO-05  P2  Clean lathe coolant filter       Mech  30 min  scheduled
  day  10  WO-07  P2  Grease conveyor chain            Lube  35 min  scheduled
  day  12  WO-04  P3  Check pump seals                 Mech  40 min  scheduled
  day  12  WO-05  P2  Clean lathe coolant filter       Mech  30 min  scheduled
  day  13  WO-01  P4  Lubricate press bearings         Lube  45 min  scheduled
Workload: Elec 180 min · Insp 90 min · Lube 205 min · Mech 240 min
```

## Entrada

`{"horizonDays":14,"tasks":[...]}`; cada tarea: `id`, `title`, `asset`, `priority` (1–5), `dueInDays`, `recurrenceDays` (0 = única), `estimatedMinutes`, `skill`.

```console
$ ./bin/ara1238 plan exemplo/tasks.json
$ ./bin/ara1238 plan exemplo/tasks.json --json
```

## Cómo ejecutarlo

Requiere Python 3.10+. Cero dependencias, solo biblioteca estándar.

```console
$ make check
$ ./bin/ara1238 serve
```

Luego abre http://127.0.0.1:12380 — inglés por defecto, selector EN/PT/ES, preferencia guardada en `localStorage`.

## API (solo local)

- `GET /api/health` → `{"ok":true,"agente":"ara1238","porta":12380}`
- `GET /api/demo` → demo input + result
- `POST /api/plan` → JSON input as above, returns `{summary, items}`

## Pruebas

```console
$ make check
```

Tests cover the core math/rules, the API, deterministic chart output, and
the trilingual contract: EN/PT/ES dictionaries share the exact same keys,
the selector defaults to English and persists in `localStorage`, and the
three READMEs link to each other.

## Privacidad

Todo corre en tu máquina, solo en `127.0.0.1:12380`: sin cuenta, sin telemetría, sin red externa, sin CDN. Tu entrada nunca sale del ordenador.

## Límites honestos

Límites honestos: programador local de las tareas que listas; no despacha cuadrillas, no compra piezas ni juzga la seguridad. Confirma el trabajo crítico con personal cualificado y procedimientos de bloqueo.

## Licencia

MIT © 2026 allyxzs. Parte de la familia ARA (12xx — Trabajo, Negocios & Producción).
