# Dicionário dos dados

`data/features.csv` tem uma linha por pregão e 58 colunas. As principais:

## Preço e retorno

| Coluna | O que é |
|---|---|
| `spot` | Fechamento do BOVA11 no dia |
| `ret_1d`, `ret_5d`, `ret_20d` | Retorno acumulado em 1, 5 e 20 pregões |
| `rv_5d`, `rv_20d` | Volatilidade realizada (desvio-padrão anualizado dos retornos) |
| `dist_ma5`, `dist_ma20` | Distância do preço à média móvel de 5 e 20 dias |
| `rsi_14` | Índice de força relativa (0–100; acima de 70 = sobrecomprado) |
| `gap` | Abertura de hoje vs. fechamento de ontem |
| `range_intraday` | Amplitude do dia (máxima − mínima) sobre o fechamento anterior |
| `vol_ratio` | Volume do dia dividido pela média de 20 dias |
| `next_ret` | Retorno do próximo pregão (o alvo do estudo) |
| `next_up` | 1 se o próximo pregão subiu, 0 se caiu |

## Opções: exposições

| Coluna | O que é |
|---|---|
| `gex` | Gamma exposure: quanto os dealers precisam comprar/vender para se proteger de cada 1% de movimento. Positivo = mercado “amortece”; negativo = “acelera”. |
| `dex` | Delta exposure: exposição direcional agregada das opções. |
| `vex` | Vega exposure: sensibilidade a mudanças de volatilidade. |
| `tex` | Theta exposure: dinheiro que os compradores perdem por dia de decaimento. |
| `front_gex` | O mesmo GEX, só do vencimento mais próximo. |

## Opções: posicionamento

| Coluna | O que é |
|---|---|
| `oi_total` | Contratos em aberto (call + put) |
| `pcr_oi` | Put/call ratio por open interest |
| `pcr_vol` | Put/call ratio por volume negociado |
| `oi_concentration` | Fração do OI total concentrada no strike principal |
| `top_oi_strike` | Strike com maior OI |
| `dist_top_oi` | Distância do spot até esse strike (%) |
| `d_oi_total` | Variação do OI total vs. dia anterior |

## Volatilidade implícita

| Coluna | O que é |
|---|---|
| `iv_atm` | IV média das opções no dinheiro |
| `iv_140_180`, `iv_148_188` | IV média no range de strikes fixo |
| `iv_pm5pct`, `iv_pm10pct` | IV média em torno do spot (±5%, ±10%) |
| `skew_*` | put IV − call IV na mesma janela (positivo = put mais cara) |
| `front_iv`, `front_skew` | IV e skew do vencimento mais próximo |
| `term_slope` | IV do vencimento curto menos IV do longo (inclinação da curva) |
| `spread_atm` | Spread médio de bid-ask no strike ATM (proxy de liquidez) |

## Max pain

| Coluna | O que é |
|---|---|
| `max_pain` | Strike que minimiza a “dor” total dos compradores de opções |
| `dist_mp` | Distância do spot ao max pain (%) |
| `front_mp` | Max pain só do vencimento mais próximo |

## Como os dados foram construídos

1. Cada arquivo `venc ... fechamento (data).csv` da B3 é lido com o parser oficial do
   projeto BOVA11 (aceita os dois layouts de coluna e junta o arquivo `Volume`).
2. As gregas (delta, gamma, theta, vega) vêm prontas do arquivo da B3.
3. As exposições são somadas ponderando pelo OI de cada contrato.
4. A IV média por faixa é a média simples das IVs dos strikes dentro da faixa, por
   vencimento, e depois a média entre vencimentos.
5. O que não tem cotação fica vazio — nunca é preenchido com zero.
