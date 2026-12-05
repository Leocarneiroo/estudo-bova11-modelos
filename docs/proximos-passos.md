# Do estudo à operação

Como transformar este repositório em uma base operacional, sem pular etapas.

## Etapa 1 — Pipeline diário de dados

O projeto original já coleta e organiza as cadeias da B3. Falta automatizar a
geração da tabela de features após o fechamento:

```
fechamento B3 → parse das cadeias → features.csv do dia → append no histórico
```

Critério de pronto: rodar sozinho todo dia útil até 18h30 e falhar de forma visível
quando faltar arquivo.

## Etapa 2 — Sinal antes da abertura

Com o fechamento de D, rodar os modelos e publicar o sinal de D+1:

| Campo | Exemplo |
|---|---|
| Data do sinal | 2026-12-07 |
| Modelo | ARIMA(1,0,0) |
| Direção | vendido |
| Confiança | projeção −0,07% |
| Versão | v1.0 (regra congelada em 05/12) |

Publicar em painel (mesmo formato do dashboard) e registrar em arquivo imutável.

## Etapa 3 — Regras de execução

Sem isso, backtest não vira operação:

- **Tamanho**: fração fixa do capital por operação (ex.: 5%) ou vol-target.
- **Entrada**: a mercado nos últimos 10 minutos do pregão.
- **Saída**: a mercado no fechamento do dia seguinte.
- **Stop**: definir se existe (o estudo não usa stop).
- **Custos**: incluir emolumentos, corretagem e spread no P&L oficial.
- **Conflito entre modelos**: definir prioridade (ex.: ARIMA decide, skew filtra).

## Etapa 4 — Papel por 3 meses

- Registrar o sinal de cada dia antes da abertura (carimbo de tempo).
- Calcular o P&L teórico com custos.
- Comparar com o backtest: acerto, P&L e drawdown.
- Critério de sucesso definido **antes**: acerto ≥ 55%, P&L positivo e drawdown
  máximo ≤ 10% em 60 operações.

## Etapa 5 — Capital real (só se as etapas anteriores passarem)

- Começar com valor mínimo e aumentar apenas com resultados consistentes.
- Monitorar desvio entre sinal e execução.
- Reavaliar o modelo a cada trimestre, sem trocar a regra no meio do caminho.

## Roadmap técnico

| # | Entrega | Depende de |
|---|---|---|
| 1 | Coleta automática + features diárias | projeto BOVA11 |
| 2 | Sinal diário dos 4 modelos + log imutável | etapa 1 |
| 3 | Painel de acompanhamento (backtest vs. papel) | etapa 2 |
| 4 | Módulo de custos e sizing | etapa 3 |
| 5 | Rotina de paper trading com relatório semanal | etapa 4 |
| 6 | Avaliação e decisão sobre capital real | etapa 5 |

## O que **não** fazer

- Não trocar o modelo depois de ver o resultado do mês.
- Não aumentar posição para "recuperar" perdas.
- Não operar sem custos modelados.
- Não tratar backtest de 88 dias como prova de lucro.
