import numpy as np
import rainflow
import pandas as pd

A = 1e12
m = 3.0

def stress_to_cycles(stress):
    return A * (stress ** -m)

def compute_damage(load_series):
    cycles = rainflow.extract_cycles(load_series)

    damage = 0.0
    rows = []

    for cycle in cycles:
        rng = cycle[0]
        mean = cycle[1]
        count = cycle[2]

        if rng <= 0:
            continue

        Nf = stress_to_cycles(abs(rng))
        d = count / Nf
        damage += d

        rows.append((rng, count, Nf, d))

    df = pd.DataFrame(rows, columns=[
        "stress_range", "count", "cycles_to_failure", "damage"
    ])

    return damage, df