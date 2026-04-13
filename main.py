#!/usr/bin/env python3
"""Seaborn demo using the functional API.

The object's API usage in the previous version raised:
  TypeError: mark must be a Mark instance, not <class 'seaborn._stats.counting.Hist'>

To reliably demonstrate seaborn plotting across environments, this
script uses the well-supported functional API (sns.histplot + sns.kdeplot).
Run with: python main.py
"""

from __future__ import annotations
import seaborn as sns
import matplotlib.pyplot as plt


def main() -> None:
    """Load example data and show a histogram with an overlaid KDE using seaborn's functional API."""
    sns.set_theme(style="whitegrid")

    df = sns.load_dataset("tips")

    fig, ax = plt.subplots()

    # Histogram (density) by time of day
    sns.histplot(
        data=df,
        x="total_bill",
        hue="time",
        bins=25,
        stat="density",
        alpha=0.6,
        ax=ax,
    )

    # Overlay KDEs for each hue level; common_norm=False keeps each KDE on its own scale
    sns.kdeplot(
        data=df,
        x="total_bill",
        hue="time",
        common_norm=False,
        ax=ax,
        linewidth=2,
    )

    ax.set_title("Total bill distribution by time (histogram + KDE)")
    ax.set_xlabel("Total bill")
    ax.set_ylabel("Density")

    fig.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
