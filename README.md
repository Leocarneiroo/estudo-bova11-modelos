# Estudo BOVA11 — quatro modelos tentando adivinhar o pregão seguinte

Este repositório é um estudo independente, feito com os dados do dashboard BOVA11:
148 pregões de cadeias de opções da B3 e o fechamento do ETF. A pergunta é simples e
antiga: **dá para prever se o BOVA11 fecha em alta ou em baixa no dia seguinte?**

A resposta curta: **quase**. Um dos modelos (ARIMA) ganha dinheiro com 51% de acerto,
outro (skew mensal) acerta 58%, e o melhor resultado do estudo anterior (skew do
vencimento mais longo) chega a 63%. Mas todos dependem de um único dia excepcional —
e é aí que a história fica interessante.

> **Aviso:** isto é estudo, não recomendação. Nenhum número aqui desconta custos de
> corretagem, emolumentos ou slippage.

---

## Para quem não é do mercado: 5 passos

### 1. O que está sendo previsto
O BOVA11 é um fundo negociado em bolsa que acompanha o Ibovespa. Todo dia ele fecha
em um preço. A pergunta do estudo é: **o fechamento de amanhã será maior ou menor que
o de hoje?**

Se o modelo acha que vai **cair**, ele "vende" o ETF (ganha se cair). Se acha que vai
**subir**, ele "compra". É uma aposta de um dia para o outro.

### 2. Como o teste evita trapaça
Seria fácil olhar o passado inteiro e dizer "eu teria acertado". O estudo faz diferente:
para cada dia, o modelo é treinado **só com o que existia até ontem** e testado no
resultado de hoje. Depois avança um passo e repete. Isso se chama *walk-forward*.

É como um aluno que estuda até a véspera e faz a prova no dia seguinte — sem colar.
Nada de usar informação do futuro.

### 3. As duas notas: acerto e dinheiro
- **Acerto** = em quantos dias a direção prevista aconteceu.
- **P&L** (profit and loss) = quanto dinheiro a estratégia teria feito.

As duas notas podem discordar. Acertar 60% das vezes com ganhos de 0,5% e erros de
1,5% dá prejuízo. Por isso o estudo mostra as duas, sempre.

### 4. O teste do dia único
Em 23/10/2026 o mercado caiu 14,5% no dia seguinte (o pregão de 26/10). Qualquer
modelo que estivesse vendido naquele dia parece genial. Por isso todo resultado é
mostrado **com e sem esse dia**. Se o modelo só funciona por causa dele, não é
modelo — é sorte.

### 5. O que sobra
Sobra um retrato honesto: modelos com acerto de 51% a 63%, com resultados que variam
de +2% a +16% quando o dia excepcional é removido. É pouco para operar com dinheiro
real, mas é o suficiente para entender onde está (e onde não está) a informação.

---

## Os quatro modelos, em português

| Modelo | O que ele faz, em uma frase |
|---|---|
| **ARIMA(1,0,0)** | Olha o retorno de ontem e a média de longo prazo e projeta o retorno de amanhã. Se a projeção é positiva, compra. |
| **ARIMA(2,0,0)** | Igual, mas olha dois dias para trás. Adiciona complexidade e **não muda o sinal em nenhum dos 88 dias**. |
| **Skew mensal** | Compara o preço da put com o da call no vencimento mensal. Put mais cara = medo = vende. Call mais cara = otimismo = compra. |
| **SETAR** | Mantém dois modelos separados: um treinado nos dias em que o mercado subiu, outro nos dias em que caiu. Usa o regime de ontem para escolher qual modelo escutar. |

### O que é "skew", sem jargão
Uma **call** é o direito de comprar; uma **put**, o direito de vender. Quando muita
gente quer se proteger de queda, a put fica mais cara e sua volatilidade implícita
(IV) sobe acima da call. Essa diferença é o **skew**. Skew positivo = mercado pagando
caro por proteção = sinal de cautela.

---

## Resultados

Janela de teste: **88 pregões** (junho a dezembro de 2026), sempre fora da amostra.
Referência ("sempre vendido"): acerta 61,4% e rende +12,1%.

| Estratégia | Acerto | P&L | P&L sem 23/10 | Máx. drawdown |
|---|---:|---:|---:|---:|
| Sempre vendido (referência) | 61,4% | +12,1% | **−2,4%** | −14,4% |
| ARIMA(1,0,0) | 51,1% | **+30,6%** | **+16,1%** | −7,2% |
| ARIMA(2,0,0) | 51,1% | +30,6% | +16,1% | −7,2% |
| Skew mensal | 58,3% | +16,7% | +2,1% | −9,7% |
| SETAR | 46,6% | +24,1% | +9,6% | −6,7% |

Leituras que importam:

1. **Acerto não é dinheiro.** O SETAR acerta 46,6% — menos que cara-ou-coroa — e ainda
   assim rende +24,1%, porque acerta nos dias em que o mercado se move mais.
2. **O ARIMA é o melhor em dinheiro e o pior em acerto.** Ele ganha por estar vendido
   durante a queda de outubro, não por adivinhar o dia.
3. **O skew mensal é o mais "honesto"**: 58,3% de acerto, mas só +2,1% sem o crash.
4. **ARIMA(2) não agrega**: mesmo resultado do ARIMA(1), dia a dia, com uma variável a mais.

> Observação de pesquisa: no estudo completo, o skew do **vencimento mais longo**
> (não a média dos mensais) chegou a 62,8% de acerto e +10,6% sem o crash. É a
> variante mais promissora para a próxima etapa.

Na página HTML (`web/index.html`) estão a curva de capital dia a dia, o gráfico do
teste do dia único e o resultado mês a mês.

---

## Como rodar

Requisitos: Python 3.9+ com `pandas`, `numpy` e `statsmodels`.

```bash
python3 src/run_all.py
```

Isso lê `data/features.csv` e `data/skew_history.json`, roda os quatro modelos no
mesmo protocolo, grava `results/resultados.json` e regenera `web/index.html`.

Abrir a página:

```bash
open web/index.html      # macOS
```

---

## Estrutura

```
data/
  features.csv       148 pregões × 58 colunas (exposições, OI, IV, preço, momentum)
  skew_history.json  skew por data e por vencimento (151 sessões)
src/
  common.py          carga, protocolo walk-forward, métricas
  models.py          os quatro modelos
  run_all.py         roda tudo e gera os artefatos
  render.py          gera a página HTML self-contained
results/
  resultados.json    métricas, curvas, operações e resultado mensal
web/
  index.html         página do estudo (sem dependências externas)
docs/
  metodologia.md     o protocolo em detalhe
  resultados.md      tabelas completas
  limitacoes.md      o que pode dar errado
  proximos-passos.md  como isso viraria operação
```

---

## O que este estudo **não** prova

- **88 dias é pouco.** Um único regime de mercado (queda forte) domina a amostra.
- **Sem custos.** Emolumentos e spread comem uma fração relevante de cada operação.
- **Escolha depois do resultado.** Os quatro modelos foram selecionados entre ~100
  testados; isso infla o desempenho aparente.
- **Um dia manda no resultado.** Removendo 23/10, dois dos quatro modelos perdem a
  maior parte do ganho.

O caminho para virar operação está em [`docs/proximos-passos.md`](docs/proximos-passos.md):
congelar as regras, testar em papel por três meses, incluir custos e só então
considerar capital real.

---

*Estudo gerado a partir do projeto BOVA11. Dados de opções: exportações B3. Preços:
Yahoo Finance (BOVA11.SA).*
