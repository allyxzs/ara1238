# ARA 1238 · Assistente de Manutenção

[English](README.md) · **Português** · [Español](README.es.md)

![ARA 1238 Assistente de Manutenção demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1238 logo" width="96" align="left">

**Assistente roxo neon que transforma tarefas repetitivas de manutenção num quadro programado de ordens de serviço: recorrências expandidas, duplicatas removidas, carga por especialidade — privado e offline.**

<br clear="left">

![Página trilíngue](assets/print.png)

## O que faz

- **Expansão de recorrências** — tarefas repetitivas viram ordens datadas dentro do horizonte, duplicatas removidas automaticamente.
- **Quadro de prioridades** — sinais de atrasada e vence logo, ordenado por dia e prioridade, com carga em minutos por especialidade.
- **UI roxo neon em quadro** — cartões de ordens de serviço e interface trilíngue (EN padrão, PT, ES).

![Gráfico gerado pelo agente](assets/grafico.svg)

## Exemplo real (demo determinística)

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

`{"horizonDays":14,"tasks":[...]}`; cada tarefa: `id`, `title`, `asset`, `priority` (1–5), `dueInDays`, `recurrenceDays` (0 = única), `estimatedMinutes`, `skill`.

```console
$ ./bin/ara1238 plan exemplo/tasks.json
$ ./bin/ara1238 plan exemplo/tasks.json --json
```

## Como rodar

Requer Python 3.10+. Zero dependências, só biblioteca padrão.

```console
$ make check
$ ./bin/ara1238 serve
```

Depois abra http://127.0.0.1:12380 — inglês por padrão, seletor EN/PT/ES, preferência salva em `localStorage`.

## API (só local)

- `GET /api/health` → `{"ok":true,"agente":"ara1238","porta":12380}`
- `GET /api/demo` → demo input + result
- `POST /api/plan` → JSON input as above, returns `{summary, items}`

## Testes

```console
$ make check
```

Tests cover the core math/rules, the API, deterministic chart output, and
the trilingual contract: EN/PT/ES dictionaries share the exact same keys,
the selector defaults to English and persists in `localStorage`, and the
three READMEs link to each other.

## Privacidade

Tudo roda na sua máquina, só em `127.0.0.1:12380`: sem conta, sem telemetria, sem rede externa, sem CDN. Sua entrada nunca sai do computador.

## Limites honestos

Limites honestos: agendador local das tarefas que você lista; não despacha equipes, não compra peças nem julga segurança. Confirme trabalhos críticos com equipe qualificada e procedimentos de bloqueio.

## Licença

MIT © 2026 allyxzs. Parte da família ARA (12xx — Trabalho, Negócios & Produção).
