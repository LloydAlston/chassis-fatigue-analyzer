import numpy as np
from src.generate_data import generate_synthetic_load
from src.fatigue_analysis import compute_damage
from src.plot_results import plot_load, plot_damage_accumulation

def main():
    df = generate_synthetic_load()

    plot_load(df["time"], df["load"])

    total_damage, damage_df = compute_damage(df["load"])

    print("Cycles counted:", len(damage_df))
    print("Total fatigue damage:", total_damage)
    print("Finite:", np.isfinite(total_damage))
    print("Remaining life factor:", 1 / total_damage if total_damage > 0 else float("inf"))

    plot_damage_accumulation(damage_df)

if __name__ == "__main__":
    main()