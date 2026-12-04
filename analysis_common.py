"""Shared data loading, reporting, and linear-fit calculations."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import linregress

BASE = Path(__file__).resolve().parent
RESULTS = BASE / 'results'
COLS = ['X1','X2','X3','X4','X5','X6','X7','X8','Y1','Y2']
LOAD_UNIT = 'dataset load units'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11,
                     'axes.spines.top':False,'axes.spines.right':False})


def load_data():
    path = BASE / 'data' / 'ENB2012_data.xlsx'
    if not path.is_file():
        raise FileNotFoundError(f'Missing {path}. Keep the data folder beside the Python scripts.')
    raw = pd.read_excel(path, engine='openpyxl')
    raw.columns = raw.columns.astype(str).str.strip()
    if not set(COLS).issubset(raw.columns):
        raise ValueError('Expected spreadsheet headers X1 through X8, Y1, and Y2.')
    data = raw.dropna(how='all')[COLS].apply(pd.to_numeric, errors='coerce')
    if not np.isfinite(data.to_numpy()).all():
        raise ValueError('Non-numeric, missing, or infinite values found. Inspect before analysis.')
    if data.duplicated(COLS[:8]).any():
        raise ValueError('Duplicate input configurations found. Inspect before analysis.')
    RESULTS.mkdir(exist_ok=True)
    return data


def linear_fit(x, y):
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    f = linregress(x, y)
    fitted = f.slope*x + f.intercept
    residuals = y-fitted
    sst = np.sum((y-y.mean())**2)
    return {'slope':float(f.slope),'intercept':float(f.intercept),
            'r':float(f.rvalue),'r_squared':float(1-np.sum(residuals**2)/sst),
            'rmse':float(np.sqrt(np.mean(residuals**2)))}, fitted, residuals


def save_report(question, lines, metrics):
    text = '\n'.join(lines)+'\n'
    print(text, flush=True)
    (RESULTS/f'question{question}_output.txt').write_text(text, encoding='utf-8')
    (RESULTS/f'question{question}_metrics.json').write_text(json.dumps(metrics, indent=2), encoding='utf-8')
    height=max(5,0.25*len(lines)+0.5)
    fig=plt.figure(figsize=(13,height),facecolor='#f5f7fa')
    fig.text(0.025,0.97,text,va='top',family='monospace',fontsize=10,color='#132d46')
    fig.savefig(RESULTS/f'question{question}_output.png',dpi=150,bbox_inches='tight')
    plt.close(fig)


def finish(fig, filename):
    fig.savefig(RESULTS/filename,dpi=200,bbox_inches='tight')
    plt.close(fig)
