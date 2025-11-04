import pandas as pd
import numpy as np
from matplotlib import pyplot as plt
import os


plt.rcParams.update(
    {
        "font.size": 18,
        "font.family": "sans-serif",
        "font.sans-serif": "Arial",
        "font.weight": "bold",
        "axes.labelweight": "bold",
        "axes.titleweight": "bold",
        "figure.titleweight": "bold",
    }
)
CHART_OUT_DIR = "charts"
if not os.path.exists(CHART_OUT_DIR):
    os.makedirs(CHART_OUT_DIR)


# Plot 1: Voltage vs Power
plt.subplots(figsize=(10, 10))


colors = []

plt.legend()
plt.tight_layout()

plt.savefig(
    os.path.join(
        CHART_OUT_DIR,
        f"plot1.jpg",
    ),
    bbox_inches="tight",
    dpi=400,
)


plt.show()
