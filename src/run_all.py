#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Roda os quatro modelos, grava results/resultados.json e gera a página HTML."""

import json
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from common import evaluate, load_features, load_skew, RESULTS, START, CRASH_DAY
from models import run_arima, run_setar, run_skew_mensal

MODELS = [
    ('arima100', 'ARIMA(1,0,0)', 'Série temporal clássica: usa o último retorno e a média de longo prazo para projetar o próximo.'),
    ('arima200', 'ARIMA(2,0,0)', 'Igual ao anterior, mas olha dois dias para trás. Não mudou o sinal em nenhum dos 88 dias.'),
    ('skew_mensal', 'Skew mensal', 'Termômetro de medo: se a put do vencimento mensal está mais cara que a call, o modelo vende o índice.'),
    ('setar', 'SETAR', 'Dois modelos separados: um para dias de alta e outro para dias de baixa.'),
]


def main():
    df = load_features()
    skew = load_skew()

    results = []

    # baseline: vendido em todos os pregões
    base = [(d, 0.4) for d in df.iloc[START:].date]
    results.append(evaluate(df, base, 'baseline'))
    results[-1].update({'name': 'Sempre vendido', 'desc': 'Referência: vende o índice todo dia, sem modelo.'})

    runners = {
        'arima100': lambda: run_arima(df, (1, 0, 0)),
        'arima200': lambda: run_arima(df, (2, 0, 0)),
        'skew_mensal': lambda: run_skew_mensal(df, skew),
        'setar': lambda: run_setar(df),
    }

    for key, name, desc in MODELS:
        signals = runners[key]()
        r = evaluate(df, signals, key)
        r.update({'name': name, 'desc': desc})
        results.append(r)

    payload = {
        'generated': pd.Timestamp.now().strftime('%d/%m/%Y %H:%M'),
        'start': START,
        'n_total': int(len(df)),
        'n_oos': int(results[0]['n']),
        'models': results,
    }

    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, 'resultados.json'), 'w', encoding='utf-8') as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    print('%-14s %7s %8s %9s %8s' % ('modelo', 'acerto', 'P&L', 'sem crash', 'max DD'))
    for r in results:
        print('%-14s %6.1f%% %+7.1f%% %+8.1f%% %7.1f%%' % (
            r['name'], r['acc'], r['pnl'], r['pnl_ex_crash'], r['max_dd']))

    import render
    render.build(payload)
    print('JSON: results/resultados.json')
    print('HTML: web/index.html')
    return 0


if __name__ == '__main__':
    sys.exit(main())
