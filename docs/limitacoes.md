# Limitações

Este estudo é honesto sobre o que **não** prova. Leia antes de usar qualquer número.

## 1. Amostra pequena e de um único regime

- 88 pregões fora da amostra (jun–dez/2026), durante uma queda forte do índice.
- Um modelo treinado e testado num mercado de baixa pode não funcionar em alta.
- Com 88 dias, o erro padrão da acurácia é de ~5 pontos percentuais: 51% e 58% não
  são estatisticamente distinguíveis.

## 2. Um dia manda no resultado

- 23/10 responde por 47% a 205% do P&L dos modelos.
- Sem esse pregão, dois dos quatro perdem a maior parte do ganho.
- Qualquer modelo que dependa de um evento não é operacional.

## 3. Custo de execução

Nenhum P&L desconta:

- emolumentos e corretagem (B3 + corretora);
- spread entre compra e venda;
- slippage de execução;
- custo de aluguel, se a estratégia vender descoberto.

Com P&L médio de 0,14% a 0,35% por operação, custos de 0,05%–0,10% já corroem uma
fatia grande do retorno.

## 4. Viés de seleção

- Os quatro modelos foram escolhidos entre ~100 configurações testadas em estudos
  anteriores.
- Escolher os melhores **depois** de ver o resultado infla o desempenho aparente.
- A única validação que resolve isso é prospectiva: congelar a regra e testar para frente.

## 5. Dados

- 40 pregões de 2026 não têm CSV no projeto e 4 sessões não têm IV em nenhum vencimento.
- OI e volume vêm do arquivo `Volume`; vencimentos sem esse par entram com OI zero.
- IV é calculada a partir das cotações da B3; dias ilíquidos produzem IV ruidosa.
- O skew do vencimento mensal usa média entre vencimentos, não um único contrato.

## 6. Premissas do backtest

- Execução no fechamento (preço de fechamento do dia D), o que na prática exige uma
  ordem a mercado perto do fechamento.
- Sem limite de liquidez: assume-se que é possível comprar/vender o tamanho desejado.
- Sem financiamento: a posição vendida não paga aluguel no cálculo.
- Operação de 1 dia: entra no fechamento de D, sai no fechamento de D+1.

## 7. O que isso significa

Os resultados são **evidência exploratória**, não prova de lucro. Servem para:

- mostrar que acurácia sozinha engana;
- identificar que o sinal útil está no prazo longo do skew, não no vencimento da semana;
- justificar um teste prospectivo controlado antes de qualquer capital real.
