#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Os quatro modelos do estudo.

Todos devolvem uma lista de (date, p_alta) apenas para a janela fora da
amostra (a partir da sessão START), sempre com informação disponível até D.
"""

import warnings

import numpy as np
import pandas as pd

from common import START, STEP, monthly_skew_series

warnings.filterwarnings('ignore')


def run_arima(df, order):
    """ARIMA sobre o retorno diário. Sinal = direção do retorno previsto."""
    from statsmodels.tsa.arima.model import ARIMA

    out = []
    for t0 in range(START, len(df), STEP):
        tr, te = df.iloc[:t0], df.iloc[t0:t0 + STEP]
        if not len(te):
            continue
        y = tr.ret_1d.fillna(0).values * 100
        try:
            fc = float(ARIMA(y, order=order).fit().forecast(steps=1)[0])
        except Exception:
            fc = 0.0
        p = 0.6 if fc > 0 else 0.4
        for row in te.itertuples():
            out.append((row.date, p))
    return out


def run_setar(df):
    """SETAR: dois AR(1), um para dias de alta e outro para dias de baixa."""
    out = []
    for t0 in range(START, len(df), STEP):
        tr, te = df.iloc[:t0], df.iloc[t0:t0 + STEP]
        if not len(te):
            continue
        x = tr.ret_1d.fillna(0).values
        y = tr.next_ret.values
        coefs = {}
        for regime in (-1, 1):
            mask = (np.sign(x) == regime)
            if mask.sum() >= 10:
                A = np.column_stack([np.ones(mask.sum()), x[mask]])
                coefs[regime] = np.linalg.lstsq(A, y[mask], rcond=None)[0]
            else:
                coefs[regime] = np.array([y.mean(), 0.0])
        last = x[-1]
        c = coefs[1 if last > 0 else -1]
        exp = c[0] + c[1] * last
        p = 0.6 if exp > 0 else 0.4
        for row in te.itertuples():
            out.append((row.date, p))
    return out


def run_skew_mensal(df, skew_hist):
    """Skew do vencimento mensal: positivo (put caro) -> vende; negativo -> compra."""
    series = monthly_skew_series(skew_hist)
    out = []
    for row in df.iloc[START:].itertuples():
        d = pd.Timestamp(row.date).date()
        if d not in series:
            continue
        skew = series[d]
        out.append((row.date, 0.6 if skew < 0 else 0.4))
    return out
