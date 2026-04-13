#!/usr/bin/env python3
"""Seaborn object-api demo (seaborn 0.12+).

This script demonstrates the seaborn "object" API using the example
"tips" dataset. It overlays a histogram (binned counts as bars) and a
fitted gamma PDF per hue level using the object-oriented interface.

Run with: python main.py
"""

from __future__ import annotations
import math
from typing import Tuple

import numpy as np
import pandas as pd
import seaborn as sns
from seaborn import objects as so

# Try to import scipy's gamma PDF; fall back if not available.
try:
    from scipy.stats import gamma as _scipy_gamma  # type: ignore
    _HAS_SCIPY = True
except Exception:
    _HAS_SCIPY = False


def fit_gamma_moments(x: np.ndarray) -> Tuple[float, float]:
    """Estimate gamma parameters (shape a, scale theta) by method-of-moments.

    For the gamma distribution:
      mean = a * scale
      var  = a * scale^2

    Solve:
      a = mean^2 / var
      scale = var / mean

    If variance is zero or numerical issues occur, fall back to shape=1.
    """
    x = np.asarray(x, dtype=float)
    x = x[~np.isnan(x)]
    if x.size == 0:
        raise ValueError("Empty input to fit_gamma_moments")

    mu = np.mean(x)
    var = np.var(x, ddof=0)
    if mu <= 0 or var <= 0:
        # Degenerate; use exponential-ish fallback
        return 1.0, float(mu if mu > 0 else 1.0)

    a = mu * mu / var
    scale = var / mu
    # Guard against non-positive values
    if not np.isfinite(a) or a <= 0:
        a = 1.0
    if not np.isfinite(scale) or scale <= 0:
        scale = max(mu, 1.0)
    return float(a), float(scale)


def pdf_no_scipy(x: np.ndarray, a: float, scale: float) -> np.ndarray:
    """Compute gamma PDF without scipy: f(x) = x^(a-1) * exp(-x/scale) / (gamma(a) * scale^a)."""
    x = np.asarray(x, dtype=float)
    out = np.zeros_like(x, dtype=float)
    if a <= 0 or scale <= 0:
        return out
    # compute gamma(a) once
    try:
        ga = math.gamma(a)
    except Exception:
        # Fallback: if gamma fails for extreme parameters, return zeros
        return out
    # For x > 0, compute pdf using log-space for stability
    pos = x > 0
    if not np.any(pos):
        return out
    xp = x[pos]
    with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
        logpdf = (a - 1.0) * np.log(xp) - xp / scale - (math.log(ga) + a * math.log(scale))
        out_pos = np.exp(logpdf)
    out[pos] = out_pos
    return out


def main() -> None:
    """Load example data and show a histogram with overlaid fitted gamma PDFs using the object API."""
    sns.set_theme(style="whitegrid")

    df = sns.load_dataset("tips")
    if df is None:
        raise SystemExit("Failed to load the 'tips' dataset via seaborn.load_dataset('tips').")

    if "total_bill" not in df.columns or "time" not in df.columns:
        raise SystemExit("The 'tips' dataset does not contain the expected 'total_bill' and 'time' columns.")

    # Histogram settings
    bins = 25
    # Determine global range for the x-grid
    x_min = float(df["total_bill"].min())
    x_max = float(df["total_bill"].max())
    if not np.isfinite(x_min) or not np.isfinite(x_max) or x_max <= x_min:
        raise SystemExit("Invalid range for 'total_bill' in dataset.")

    x_grid = np.linspace(x_min, x_max, 200)
    bin_width = (x_max - x_min) / bins

    # Start the plot with the raw data histogram (Bars + Hist stat)
    p = so.Plot(df, x="total_bill", color="time")
    p.add(so.Bars(alpha=0.6), so.Hist(bins=bins))

    # For each hue level, fit a gamma and add a Line layer with the scaled PDF values.
    hue_col = "time"
    groups = df[hue_col].dropna().unique()

    for g in groups:
        sub = df[df[hue_col] == g]["total_bill"].to_numpy(dtype=float)
        if sub.size == 0:
            continue
        # Fit gamma params
        try:
            a, scale = fit_gamma_moments(sub)
        except Exception:
            # If fitting fails, skip this group
            continue

        # Evaluate PDF either with scipy (if available) or fallback implementation
        if _HAS_SCIPY:
            pdf_vals = _scipy_gamma.pdf(x_grid, a, scale=scale)
        else:
            pdf_vals = pdf_no_scipy(x_grid, a, scale)

        # Scale the PDF to histogram counts for this group:
        # expected count per bin ≈ pdf(x) * n_group * bin_width
        n_group = float(sub.size)
        scaled_pdf = pdf_vals * n_group * bin_width

        # Create a small DataFrame for this group's PDF layer.
        layer_df = pd.DataFrame(
            {
                "total_bill": x_grid,
                "time": np.repeat(g, x_grid.size),
                "pdf": scaled_pdf,
            }
        )

        # Add the line layer using the group's layer-specific data and mapping y -> "pdf".
        p.add(so.Line(linewidth=2), data=layer_df, y="pdf")

    p.show()


if __name__ == "__main__":
    main()
