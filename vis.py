#!/usr/bin/env python3
import random
import re
import subprocess
import sys

import matplotlib.pyplot as plt
import numpy as np


def run_push_swap(binary, n, strategy, trials=3):
    ops_list = []
    for _ in range(trials):
        perm = list(range(1, n + 1))
        random.shuffle(perm)
        cmd = [binary, strategy, "--bench"] + [str(x) for x in perm]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        match = re.search(r"total ops:\s*(\d+)", result.stderr)
        ops_list.append(int(match.group(1)) if match else 0)
    return sum(ops_list) / len(ops_list)


def main():
    binary = sys.argv[1] if len(sys.argv) > 1 else "./push_swap"
    strategy = sys.argv[2] if len(sys.argv) > 2 else "--simple"
    sizes = [
        5,
        10,
        20,
        30,
        50,
        75,
        100,
        150,
        200,
        300,
        400,
        500,
        1000,
        2000,
        3000,
        5000,
    ]

    results = []
    for n in sizes:
        t = 3 if n <= 100 else 1
        avg = run_push_swap(binary, n, strategy, t)
        print(f"  n={n:>4}  f(n)={avg:.0f}", flush=True)
        results.append((n, avg))

    ns = [r[0] for r in results]
    fs = [r[1] for r in results]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(ns, fs, "o-", color="#2c3e50", ms=6, lw=1.5)
    ax.set_xlabel("n")
    ax.set_ylabel("operations")
    ax.set_title(f"f(n)  [{strategy}]", fontsize=13, fontweight="bold")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(alpha=0.3, linestyle="--")

    plt.tight_layout()
    fname = f'bench_{strategy.lstrip("-")}.png'
    plt.savefig(fname, dpi=150, bbox_inches="tight")
    plt.show()
    print(f"Saved: {fname}")


if __name__ == "__main__":
    main()
