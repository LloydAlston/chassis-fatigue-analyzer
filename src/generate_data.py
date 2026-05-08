import numpy as np
import pandas as pd

def generate_synthetic_load(n=10000, seed=42):
    np.random.seed(seed)

    t = np.linspace(0, 100, n)
    load = (
        1000 * np.sin(0.2 * t) +
        300 * np.sin(1.5 * t) +
        200 * np.random.randn(n)
    )

    df = pd.DataFrame({"time": t, "load": load})
    return df

if __name__ == "__main__":
    df = generate_synthetic_load()
    df.to_csv("data/synthetic_load.csv", index=False)