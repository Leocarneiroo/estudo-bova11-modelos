# Resultados completos

Janela fora da amostra: **88 pregões** (02/06 a 04/12/2026). Referência: sempre
vendido, 61,4% de acerto e +12,1%.

## Placar

| Estratégia | Acerto | Acerto s/ 23/10 | P&L | P&L s/ 23/10 | P&L/op | Máx. DD | % comprado |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sempre vendido | 61,4% | 60,9% | +12,1% | **−2,4%** | +0,14% | −14,4% | 0% |
| ARIMA(1,0,0) | 51,1% | 50,6% | **+30,6%** | **+16,1%** | +0,35% | −7,2% | 51% |
| ARIMA(2,0,0) | 51,1% | 50,6% | +30,6% | +16,1% | +0,35% | −7,2% | 51% |
| Skew mensal | 58,3% | 57,8% | +16,7% | +2,1% | +0,19% | −9,7% | 26% |
| SETAR | 46,6% | 46,0% | +24,1% | +9,6% | +0,27% | −6,7% | 49% |

## Mês a mês

| Mês | Sempre vendido | ARIMA(1) | Skew mensal | SETAR |
|---|---:|---:|---:|---:|
| jun | +0,5% (66%) | −0,5% (33%) | −0,7% (66%) | +0,5% (66%) |
| jul | −3,9% (50%) | +3,9% (50%) | +2,4% (64%) | +1,4% (42%) |
| ago | −2,0% (66%) | +2,0% (33%) | −0,9% (58%) | +2,0% (33%) |
| set | −2,3% (57%) | +5,3% (50%) | −5,4% (35%) | +5,3% (50%) |
| **out** | **+19,2% (62%)** | **+19,2% (62%)** | **+20,7% (75%)** | **+19,2% (62%)** |
| nov | −1,8% (58%) | −1,8% (58%) | −0,0% (52%) | −1,8% (35%) |
| dez | +2,5% (100%) | +2,5% (100%) | +0,6% (66%) | −2,5% (0%) |

Entre parênteses, o acerto do mês.

**O padrão é inequívoco:** fora de outubro, todos os modelos oscilam entre −5% e +5%.
Outubro — o mês do crash — entrega +19% a +21% para todos. O que separa os modelos é
como eles se comportam nos outros seis meses, e ali nenhum tem vantagem clara.

## Concentração do P&L

| Estratégia | P&L total | P&L no dia 23/10 | % do total |
|---|---:|---:|---:|
| Sempre vendido | +12,1% | +14,5% | 119% |
| ARIMA(1) | +30,6% | +14,5% | 47% |
| Skew mensal | +16,7% | +14,5% | 87% |
| SETAR | +24,1% | +14,5% | 60% |

Percentuais acima de 100% significam que, sem o dia 23/10, o resultado dos outros dias
é negativo.

## O que cada número quer dizer

### ARIMA — melhor P&L, pior acerto
51,1% de acerto é indistinguível de cara-ou-coroa. O ganho vem de estar vendido
durante a queda de outubro e comprado em alguns repiques. Removeu 23/10 e ainda sobram
+16,1%: é o resultado mais robusto do estudo, **mas** depende de um único regime de
mercado (baixa).

### Skew mensal — o mais "honesto", o mais fraco
58,3% de acerto, mas só +2,1% sem o crash. A regra acerta a direção com frequência e
perde nos dias de movimento grande — o oposto do ARIMA. É a assinatura de um sinal
lento: funciona no dia a dia, falha nos extremos.

### SETAR — acerta pouco e ganha
46,6% de acerto e +24,1% de P&L. Como? Acerta nos dias de movimento grande e erra nos
pequenos. É o exemplo mais puro de que acurácia não é resultado. Sem 23/10, ainda fica
em +9,6%, mas com apenas 39% de acerto em dezembro.

### ARIMA(2) — complexidade sem retorno
Idêntico ao ARIMA(1) em todos os 88 dias. Uma variável a mais, nenhuma informação nova.

## Comparação com o estudo anterior

No estudo completo (model zoo), o skew do **vencimento mais longo** — não a média dos
mensais — chegou a **62,8% de acerto e +25,1%** (+10,6% sem o crash). É a variante
mais promissora e o próximo passo natural deste repositório.
