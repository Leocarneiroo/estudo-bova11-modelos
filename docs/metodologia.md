# Metodologia

## 1. Os dados

| Arquivo | Conteúdo |
|---|---|
| `data/features.csv` | 148 pregões × 58 colunas: exposições (GEX/DEX/VEX/TEX), OI, volume, IV por faixa de strike, max pain, preço, momentum e volatilidade realizada. |
| `data/skew_history.json` | 151 sessões com IV média de call e put por vencimento (151 × 5 vencimentos, em média). |

O feature store foi construído a partir das cadeias de opções da B3 (`data/` do projeto
original) e dos fechamentos do `BOVA11.SA`. Cada linha é um pregão e contém apenas
informação disponível naquele fechamento.

## 2. O alvo

`next_ret` = variação percentual do fechamento de D para o fechamento do próximo
pregão. O alvo binário é `next_up = 1` se `next_ret > 0`.

## 3. O protocolo walk-forward

```
para cada bloco de 15 pregões a partir do 60º:
    treina com todos os dias anteriores
    prevê os 15 dias seguintes, um a um
    avança o bloco
```

- **Nunca** há informação do futuro: a previsão de D+1 usa o modelo treinado até D.
- O retreino a cada 15 dias simula a rotina de uma mesa: refazer o modelo de tempos
  em tempos com os dados mais recentes.
- A janela fora da amostra resultante tem **88 pregões**.

## 4. Os modelos

### ARIMA(1,0,0)
Modelo autorregressivo de média móvel aplicado ao retorno diário:

```
r(t+1) = c + φ·r(t) + ε
```

Treinado sobre os retornos até D, projeta o retorno de D+1. Sinal: comprado se a
projeção > 0, vendido caso contrário.

É o "avô" dos modelos de série temporal — simples, interpretável e sem features
de opções.

### ARIMA(2,0,0)
Mesma ideia com dois defasamentos:

```
r(t+1) = c + φ₁·r(t) + φ₂·r(t-1) + ε
```

Serve para testar se há memória de dois dias. Neste estudo, **não mudou o sinal em
nenhum dos 88 dias** e produziu exatamente o mesmo resultado.

### Skew mensal
Para cada dia, calcula-se o skew médio dos vencimentos mensais:

```
skew = put_iv_média − call_iv_média
```

- `skew > 0`: a proteção (put) está mais cara que a aposta de alta (call) → sinal de
  cautela → **vendido**.
- `skew < 0`: o mercado paga mais pela call → **comprado**.

Não há treinamento: é uma regra fixa aplicada ao dado do dia.

### SETAR (threshold autoregression)
Dois AR(1) separados, escolhidos pelo sinal do retorno do dia anterior:

```
se r(t) > 0:  r(t+1) = a + b·r(t)
se r(t) < 0:  r(t+1) = c + d·r(t)
```

Cada regime é estimado apenas com os dias daquele regime. No dia D, olha-se o sinal
de r(D) e usa-se o modelo correspondente para prever D+1.

## 5. As métricas

| Métrica | Definição |
|---|---|
| Acerto | % de dias em que a direção prevista se confirmou |
| P&L | soma dos retornos das operações (±`next_ret`), em % |
| P&L/operação | média por dia operado |
| P&L sem 23/10 | mesmo cálculo excluindo o pregão de véspera do crash |
| Máx. drawdown | maior queda da curva de capital desde o topo anterior |
| % dias comprado | fração de dias em que o modelo ficou comprado |

## 6. Por que "sem 23/10"

Em 23/10 o modelo estava vendido e o mercado caiu 14,5% no dia seguinte. Esse único
pregão responde por 47% a 205% do P&L dos modelos. Qualquer avaliação que não
separe esse dia está medindo o acidente, não a capacidade preditiva.

## 7. Reprodutibilidade

```bash
python3 src/run_all.py
```

O script é determinístico (ARIMA e SETAR não usam aleatoriedade). As únicas
dependências são pandas, numpy e statsmodels.
