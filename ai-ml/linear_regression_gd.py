#!/usr/bin/env python3
"""Linear regression from scratch (gradient descent) - no ML libraries.
Trains on a tiny CSV and prints learned weights + predictions.

Usage:
  python linear_regression_gd.py --file sample_housing.csv --target price_lakhs
"""
from __future__ import annotations
import argparse, csv
from pathlib import Path

def to_float(v: str) -> float:
    return float(v.strip())

def fit_gd(X, y, lr=0.0000001, epochs=200000):
    # feature scaling (min-max) for stable GD
    mins = [min(col) for col in zip(*X)]
    maxs = [max(col) for col in zip(*X)]
    Xs = []
    for row in X:
        Xs.append([(row[i]-mins[i])/(maxs[i]-mins[i] or 1.0) for i in range(len(row))])
    w = [0.0] * len(Xs[0])
    b = 0.0
    n = len(Xs)
    for _ in range(epochs):
        preds = [sum(w[j]*Xs[i][j] for j in range(len(w))) + b for i in range(n)]
        errs = [preds[i]-y[i] for i in range(n)]
        for j in range(len(w)):
            grad = sum(errs[i]*Xs[i][j] for i in range(n)) * 2/n
            w[j] -= lr * grad
        b -= lr * sum(errs) * 2/n
    return w, b, mins, maxs

def predict(row, w, b, mins, maxs):
    xs = [(row[i]-mins[i])/(maxs[i]-mins[i] or 1.0) for i in range(len(row))]
    return sum(w[j]*xs[j] for j in range(len(w))) + b

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True)
    ap.add_argument("--target", required=True)
    args = ap.parse_args()
    rows = list(csv.DictReader(Path(args.file).open(newline="", encoding="utf-8")))
    feat_names = [k for k in rows[0].keys() if k != args.target]
    X = [[to_float(r[f]) for f in feat_names] for r in rows]
    y = [to_float(r[args.target]) for r in rows]
    w, b, mins, maxs = fit_gd(X, y)
    print("features:", feat_names)
    print("weights (scaled space):", [round(x,6) for x in w])
    print("bias:", round(b,6))
    print("\nactual\tpredicted")
    for i,r in enumerate(rows):
        pred = predict(X[i], w, b, mins, maxs)
        print(f"{y[i]:.2f}\t{pred:.2f}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
