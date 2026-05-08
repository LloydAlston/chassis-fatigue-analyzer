import matplotlib.pyplot as plt
import numpy as np

def plot_load(time, load):
    plt.figure()
    plt.plot(time, load)
    plt.title("Chassis Load Time Series")
    plt.xlabel("Time")
    plt.ylabel("Load")
    plt.tight_layout()
    plt.show()

def plot_damage_accumulation(damage_df):
    cumulative = np.cumsum(damage_df["damage"].values)

    plt.figure()
    plt.plot(cumulative)
    plt.title("Cumulative Fatigue Damage (Miner's Rule)")
    plt.xlabel("Cycle Index")
    plt.ylabel("Damage")
    plt.tight_layout()
    plt.show()