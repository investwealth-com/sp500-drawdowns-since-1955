#!/usr/bin/env python3
"""Every S&P 500 sell-off of 15% or more since 1955, and what Treasuries, T-bills and gold did in each.

Reads data/us_monthly_returns_1955_2026.csv (monthly total returns), finds every fall of the stock index of
15% or more from a month-end high to a month-end low, and measures each asset over the same months.
Writes data/sp500_selloffs_since_1955.csv, prints the table and draws charts/selloffs_since_1955.png.

Usage (from the repository root):
  python scripts/selloffs.py              # table, CSV and chart
  python scripts/selloffs.py --min 10     # another threshold in percent (prints only, nothing is written)
Requires: Python 3.9+; matplotlib only for the chart.
"""
import argparse, csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'data' / 'us_monthly_returns_1955_2026.csv'
OUT = ROOT / 'data' / 'sp500_selloffs_since_1955.csv'
PNG = ROOT / 'charts' / 'selloffs_since_1955.png'
ASSETS = (('stock_tr', 'sp500'), ('bond10_tr', 'treasuries_10y'), ('tbill_tr', 'tbills'), ('gold_tr', 'gold'))


def load():
    with open(SRC, newline='') as f:
        return [{k: (float(v) if k != 'month' and k != 'stock_source' and v != '' else (None if v == '' else v)) for k, v in r.items()} for r in csv.DictReader(f)]


def selloffs(rows, min_fall):
    """[(peak index, trough index, recovery index or None)]; index -1 is the starting level before the first month."""
    level, lv = 1.0, []
    for r in rows:
        level *= 1 + r['stock_tr']; lv.append(level)
    L = lambda i: 1.0 if i < 0 else lv[i]
    out, peak, trough = [], -1, None
    for i in range(len(lv)):
        if lv[i] >= L(peak):                      # a new high ends the episode
            if trough is not None and lv[trough] / L(peak) - 1 <= -min_fall: out.append((peak, trough, i))
            peak, trough = i, None
        elif trough is None or lv[i] < lv[trough]:
            trough = i
    if trough is not None and lv[trough] / L(peak) - 1 <= -min_fall: out.append((peak, trough, None))
    return out


def over(rows, col, a, b):
    """Total return of one asset over the months after index a up to and including index b; None when a month is missing."""
    x = 1.0
    for r in rows[a + 1:b + 1]:
        if r[col] is None: return None
        x *= 1 + r[col]
    return x - 1


def label(a, b):
    return a[:4] if a[:4] == b[:4] else f'{a[:4]}–{b[2:4]}'


def table(rows, min_fall):
    T = []
    for p, t, rec in selloffs(rows, min_fall):
        peak_month = rows[p]['month'] if p >= 0 else 'start'
        e = {'selloff': label(peak_month, rows[t]['month']), 'peak_month': peak_month, 'trough_month': rows[t]['month'],
             'recovery_month': rows[rec]['month'] if rec is not None else '', 'months_peak_to_trough': t - p,
             'months_trough_to_new_high': rec - t if rec is not None else ''}
        for col, name in ASSETS:
            v = over(rows, col, p, t)
            e[name] = '' if v is None else round(v, 4)
        T.append(e)
    return T


def show(T):
    pc = lambda v: '    –' if v == '' else f'{v * 100:+5.0f}%'
    print(f"{'Sell-off':9} {'High':8} {'Low':8} {'New high':8} {'Down':>5} {'Back':>5}  {'S&P 500':>7} {'Treas.':>7} {'T-bills':>7} {'Gold':>7}")
    for e in T:
        print(f"{e['selloff']:9} {e['peak_month']:8} {e['trough_month']:8} {e['recovery_month']:8} {e['months_peak_to_trough']:>4}m {str(e['months_trough_to_new_high']) + 'm':>5}  "
              f"{pc(e['sp500']):>7} {pc(e['treasuries_10y']):>7} {pc(e['tbills']):>7} {pc(e['gold']):>7}")


def chart(T):
    import os, logging
    import matplotlib
    logging.getLogger('matplotlib.font_manager').setLevel(logging.ERROR)
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    BG, GRID, INK, MUTED, DIM = '#0b0e14', '#1f2630', '#e6edf3', '#8b949e', '#6e7681'
    GREEN = '#00ff84'
    COL = {'sp500': '#f85149', 'treasuries_10y': '#58a6ff', 'tbills': '#9aa4b1', 'gold': '#e3b341'}
    NAME = {'sp500': 'S&P 500', 'treasuries_10y': '10-year Treasuries', 'tbills': 'Cash (T-bills)', 'gold': 'Gold'}
    for f in Path(os.environ.get('IW_FONTS', ROOT / 'fonts')).glob('*.ttf'):   # optional: DM Sans .ttf files, else DejaVu Sans
        font_manager.fontManager.addfont(str(f))
    plt.rcParams.update({'font.family': ['DM Sans', 'DM Sans 9pt', 'DejaVu Sans'], 'font.size': 13})
    fig = plt.figure(figsize=(16, 9), dpi=200); fig.patch.set_facecolor(BG)
    fig.text(0.05, 0.915, 'InvestWealth.com', color=GREEN, fontsize=17, fontweight='bold')
    fig.text(0.05, 0.855, f'US DATA, {T[0]["peak_month"][:4]}–{T[-1]["trough_month"][:4]}', color=GREEN, fontsize=13)
    fig.text(0.05, 0.795, f'What held up in the {len(T)} big S&P 500 sell-offs since 1955', color=INK, fontsize=29, fontweight='bold')
    fig.text(0.05, 0.748, 'Total return of each asset from the month-end high of stocks to the month-end low. Falls of 15% or more.', color=MUTED, fontsize=14)
    ax = fig.add_axes([0.06, 0.17, 0.90, 0.50]); ax.set_facecolor(BG)
    TOP, BOT, w = 45, -60, 0.19
    keys = [k for _, k in ASSETS]
    for i, e in enumerate(T):
        for j, k in enumerate(keys):
            if e[k] == '': continue
            v = e[k] * 100; x = i + (j - 1.5) * (w + 0.015)
            ax.bar(x, min(v, TOP), width=w, color=COL[k], zorder=3)
            clipped = v > TOP
            ax.text(x, (min(v, TOP) + 1.2) if v >= 0 else v - 1.2, (f'{v:+.0f}' if round(v) else '0') + ('%' if clipped else ''), ha='center', va='bottom' if v >= 0 else 'top',
                    color=INK if clipped or k == 'sp500' else MUTED, fontsize=9.5, fontweight='bold' if clipped else 'normal')
    ax.axhline(0, color=MUTED, lw=1, zorder=4)
    ax.set_xlim(-0.6, len(T) - 0.4); ax.set_ylim(BOT, TOP + 9)
    ax.set_xticks(range(len(T))); ax.set_xticklabels([e['selloff'] for e in T])
    ax.set_yticks([-60, -40, -20, 0, 20, 40]); ax.set_yticklabels([f'{v:+d}%' if v else '0%' for v in (-60, -40, -20, 0, 20, 40)])
    for s in ax.spines.values(): s.set_visible(False)
    ax.tick_params(colors=MUTED, length=0, labelsize=13); ax.grid(axis='y', color=GRID, lw=.8); ax.set_axisbelow(True)
    for j, k in enumerate(keys):
        fig.patches.append(plt.Rectangle((0.06 + j * 0.16, 0.695), 0.012, 0.018, transform=fig.transFigure, color=COL[k]))
        fig.text(0.078 + j * 0.16, 0.704, NAME[k], color=INK, fontsize=13, va='center')
    fig.text(0.05, 0.085, 'Gold and T-bills: from 1972 in this file. The 1972–74 gold bar is cut at the top of the chart (+138%). Before 1970 stock returns use monthly average prices.',
             color=DIM, fontsize=11.5)
    fig.text(0.05, 0.058, 'Source: InvestWealth calculations, data of White Paper No. 1 (v1.2). Data: Robert Shiller (via DataHub.io), FRED, Yahoo Finance.', color=DIM, fontsize=11.5)
    fig.text(0.05, 0.031, 'Past returns do not guarantee future results. Educational research, not investment advice.  investwealth.com/learn/guides/stock-market-crash-protection',
             color=DIM, fontsize=11.5)
    PNG.parent.mkdir(exist_ok=True)
    fig.savefig(PNG, facecolor=BG); plt.close(fig); print('wrote', PNG.relative_to(ROOT))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--min', type=float, default=15.0, help='smallest fall in percent (default 15)')
    a = ap.parse_args()
    rows = load()
    T = table(rows, a.min / 100)
    show(T)
    if a.min == 15.0:
        with open(OUT, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(T[0].keys())); w.writeheader(); w.writerows(T)
        print('wrote', OUT.relative_to(ROOT))
        try:
            chart(T)
        except ImportError:
            print('matplotlib not installed: chart skipped')
