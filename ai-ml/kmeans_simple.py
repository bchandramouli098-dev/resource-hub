#!/usr/bin/env python3
"""Tiny k-means clustering from scratch (2D points, no ML dependencies).

Usage:
  python kmeans_simple.py --k 2 --iters 10
  python kmeans_simple.py --csv sample_housing.csv --x-col sqft --y-col price --k 3

This is a learning example (not production-grade).
"""
from __future__ import annotations

import argparse
import csv
import math
import random
from dataclasses import dataclass


@dataclass
class Point:
    x: float
    y: float


def load_csv_points(path: str, x_col: str, y_col: str) -> list[Point]:
    pts: list[Point] = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                pts.append(Point(float(row[x_col]), float(row[y_col])))
            except (KeyError, ValueError):
                continue
    return pts


def dist2(a: Point, b: Point) -> float:
    return (a.x - b.x) ** 2 + (a.y - b.y) ** 2


def mean(points: list[Point]) -> Point:
    return Point(sum(p.x for p in points) / len(points), sum(p.y for p in points) / len(points))


def kmeans(points: list[Point], k: int, iters: int, seed: int) -> tuple[list[Point], list[int]]:
    if k < 1 or k > len(points):
        raise ValueError("k must be between 1 and number of points")
    rnd = random.Random(seed)
    centroids = [points[i] for i in rnd.sample(range(len(points)), k)]
    labels = [0] * len(points)
    for _ in range(iters):
        changed = False
        # assign
        for i, p in enumerate(points):
            j = min(range(k), key=lambda c: dist2(p, centroids[c]))
            if labels[i] != j:
                labels[i] = j
                changed = True
        # update
        for c in range(k):
            cluster = [p for p, lab in zip(points, labels) if lab == c]
            if cluster:
                centroids[c] = mean(cluster)
        if not changed:
            break
    return centroids, labels


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", help="Optional CSV input")
    ap.add_argument("--x-col", default="sqft")
    ap.add_argument("--y-col", default="price")
    ap.add_argument("--k", type=int, default=2)
    ap.add_argument("--iters", type=int, default=10)
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    if args.csv:
        points = load_csv_points(args.csv, args.x_col, args.y_col)
        if not points:
            print("No valid points loaded from CSV.")
            return 2
    else:
        # Small built-in dataset (x,y) for a quick demo.
        points = [Point(1,1), Point(1.2,0.8), Point(0.8,1.1), Point(5,5), Point(5.2,4.8), Point(4.9,5.1), Point(9,1), Point(9.2,1.1), Point(8.8,0.9)]

    centroids, labels = kmeans(points, args.k, args.iters, args.seed)
    for c, cen in enumerate(centroids):
        members = [p for p, lab in zip(points, labels) if lab == c]
        xs = [p.x for p in members]
        ys = [p.y for p in members]
        print(f"cluster={c} n={len(members)} centroid=({cen.x:.3f},{cen.y:.3f}) x_range=({min(xs):.3f},{max(xs):.3f}) y_range=({min(ys):.3f},{max(ys):.3f})")
    # simple inertia
    inertia = sum(dist2(p, centroids[lab]) for p, lab in zip(points, labels))
    print(f"inertia_sum_sq={inertia:.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
