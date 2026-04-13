#!/usr/bin/env python3
"""Seaborn object-api demo (seaborn 0.12+).

This script demonstrates the seaborn "object" API using the example
"tips" dataset. It overlays a histogram (binned counts as bars) and a
KDE using the object-oriented interface.

Run with: python main.py
"""

from __future__ import annotations
import seaborn as sns
from seaborn import objects as so


def main() -> None:
    """Load example data and show a histogram with an overlaid KDE using the object API."""
    sns.set_theme(style="whitegrid")

    df = sns.load_dataset("tips")
    if df is None:
        raise SystemExit("Failed to load the 'tips' dataset via seaborn.load_dataset('tips').")

    # Build the plot using the object API:
    # - so.Hist computes the histogram bins (a stat)
    # - so.Bars draws the binned bars (a mark)
    # - so.KDE computes the kernel density (a stat)
    # - so.Line draws the KDE as a line (a mark)
    # add a gamma distribution fit instead of KDE for each , ai!
    # NOTE: Plot.add expects the mark first and the stat second (positional args).
    p = (
        so.Plot(df, x="total_bill", color="time")
        .add(so.Bars(alpha=0.6), so.Hist(bins=25))
        .add(so.Line(linewidth=2), so.KDE())
    )

    p.show()


if __name__ == "__main__":
    main()
