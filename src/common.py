#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Utilitários do estudo: carga de dados, protocolo e métricas.

Protocolo comum a todos os modelos:
  - treino expansível a partir de 60 sessões;
  - retreino a cada 15 sessões;
  - a previsão do pregão D+1 usa somente dados até D;
  - operação close-to-close, sem custos.
"""

import json
import os
import re
import datetime as dt

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
RESULTS = os.path.join(ROOT, 'results')

START = 60
STEP = 15
DAYS_MONTH = 21.0
CRASH_DAY = '2026-10-23'  # véspera da queda de 14,5% (26/10)

MESES = {'jan': 1, 'fev': 2, 'mar': 3, 'abr': 4, 'mai': 5, 'jun': 6,
         'jul': 7, 'ago': 8, 'set': 9, 'out': 10, 'nov': 11, 'dez': 12}


def load_features():
    df = pd.read_csv(os.path.join(DATA, 'features.csv'))
    return df.dropna(subset=['next_ret']).reset_index(drop=True)


def load_skew():
    with open(os.path.join(DATA, 'skew_history.json'), encoding='utf-8') as f:
        return json.load(f)


def expiry_date(label, session):
    m = re.match(r'(\d{1,2})\s+([a-z]{3})', str(label).strip().lower())
    if not m or m.group(2) not in MESES:
        return None
    month, day = MESES[m.group(2)], int(m.group(1))
    year = session.year + (1 if (month, day) < (session.month, session.day) else 0)
    return dt.date(year, month, day)


def monthly_skew_series(skew_hist):
    """Skew médio dos vencimentos mensais por sessão (semanal = tem 'W')."""
    out = {}
    for key, vencs in skew_hist.items():
        dia, mes = key.split('/')
        session = dt.date(2026, MESES[mes], int(dia))
        vals = []
        for label, s in vencs.items():
            if s.get('skew') is None or 'W' in label:
                continue
            e = expiry_date(label, session)
            if not e or (e - session).days <= 0:
                continue
            vals.append(s['skew'])
        if vals:
            out[session] = sum(vals) / len(vals)
    return out


def evaluate(df, signals, key):
    """Monta o resultado de um modelo.

    signals: lista de (date, p_alta) — p_alta > 0.5 significa comprado.
    """
    sig = pd.DataFrame(signals, columns=['date', 'p'])
    o = sig.merge(df[['date', 'next_ret', 'next_up']], on='date', how='inner')
    o['pos'] = np.where(o.p > 0.5, 1, -1)
    o['pnl'] = o.pos * o.next_ret
    o['hit'] = ((o.pos == 1) == (o.next_up == 1)).astype(int)

    pnl = o.pnl.values
    keep = (o.date != CRASH_DAY).values
    cum = np.cumsum(pnl)
    peak = np.maximum.accumulate(cum)
    dd = cum - peak

    monthly = (o.assign(m=pd.to_datetime(o.date).dt.to_period('M'))
                 .groupby('m')
                 .agg(ops=('pnl', 'size'), pnl=('pnl', 'sum'), hits=('hit', 'sum'))
                 .reset_index())
    monthly['m'] = monthly['m'].astype(str)

    down = o[o.pos == -1]
    return {
        'key': key,
        'n': int(len(o)),
        'acc': float(100 * o.hit.mean()),
        'pnl': float(100 * pnl.sum()),
        'pnl_ex_crash': float(100 * pnl[keep].sum()),
        'acc_ex_crash': float(100 * o.hit.values[keep].mean()),
        'per_trade': float(100 * pnl.mean()),
        'max_dd': float(100 * dd.min()),
        'long_share': float(100 * (o.pos == 1).mean()),
        'down_n': int(len(down)),
        'down_acc': float(100 * (down.next_up == 0).mean()) if len(down) else None,
        'down_pnl': float(-100 * down.next_ret.sum()) if len(down) else None,
        'ops_month': float(len(o) / len(o) * DAYS_MONTH),
        'curve': [round(100 * x, 2) for x in cum],
        'dates': list(o.date),
        'monthly': [{'m': r.m, 'ops': int(r.ops), 'pnl': round(100 * r.pnl, 2),
                     'acc': round(100 * r.hits / r.ops, 1)} for r in monthly.itertuples()],
        'trades': [{'date': r.date, 'pos': 'comprado' if r.pos == 1 else 'vendido',
                    'ret': round(100 * r.next_ret, 2), 'pnl': round(100 * r.pnl, 2),
                    'hit': int(r.hit)} for r in o.itertuples()],
    }
