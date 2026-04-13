#!/usr/bin/env python3
"""Simple CLI that prints a greeting and plots a histogram with a fitted gamma PDF."""

from __future__ import annotations
import sys

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

try:
    from scipy.stats import gamma as sp_gamma
    SCIPY_AVAILABLE = True
except Exception:
    SCIPY_AVAILABLE = False


def main() -> None:
    """Print a friendly greeting and show a histogram with a fitted gamma distribution."""
    print("Hello, world!")
    # Generate a sample and display a histogram with a fitted gamma PDF.
    plot_gamma_hist_with_fit(seed=12345, n_samples=1000, shape=2.0, scale=1.5)


def fit_gamma_moments(data: np.ndarray) -> tuple[float, float]:
    """Fit a gamma distribution by method-of-moments.

    Returns (shape, scale).
    """
    mean = np.mean(data)
    var = np.var(data, ddof=0)
    if mean <= 0 or var <= 0:
        raise ValueError("Data must have positive mean and variance to fit gamma by moments.")
    shape = mean * mean / var
    scale = var / mean
    return shape, scale


def plot_gamma_hist_with_fit(seed: int = 0, n_samples: int = 1000, shape: float = 2.0, scale: float = 1.0) -> None:
    """Generate a gamma sample, fit a gamma distribution, and plot histogram + fitted PDF.

    The function will use scipy's MLE fit if scipy is available; otherwise it falls back to
    a method-of-moments fit so the script remains usable without scipy.
    """
    rng = np.random.default_rng(seed)
    sample = rng.gamma(shape, scale, size=n_samples)

    # Fit distribution
    if SCIPY_AVAILABLE:
        # scipy.stats.gamma.fit returns (a, loc, scale); fix loc=0 for standard gamma
        a, loc, sc = sp_gamma.fit(sample, floc=0)
        fitted_shape, fitted_scale = float(a), float(sc)
    else:
        fitted_shape, fitted_scale = fit_gamma_moments(sample)
        loc = 0.0

    # Plot histogram using seaborn object API
    sns.set_style("whitegrid")
    fig, ax = plt.subplots()
    sns.histplot(sample, bins=30, stat="density", alpha=0.6, color="C0", label="sample histogram", ax=ax)

    xs = np.linspace(np.min(sample), np.max(sample), 300)
    if SCIPY_AVAILABLE:
        pdf = sp_gamma.pdf(xs, fitted_shape, loc=loc, scale=fitted_scale)
    else:
        # Minimal PDF implementation without scipy
        from math import gamma as math_gamma, exp
        def pdf_no_scipy(x: np.ndarray) -> np.ndarray:
            k = fitted_shape
            theta = fitted_scale
            x_pos = np.maximum(x - loc, 0)
            coef = 1.0 / (math_gamma(k) * theta**k)
            return coef * x_pos**(k - 1) * np.exp(-x_pos / theta)
        pdf = pdf_no_scipy(xs)

    sns.lineplot(x=xs, y=pdf, ax=ax, color="r", linewidth=2, label=f"fitted gamma (shape={fitted_shape:.3f}, scale={fitted_scale:.3f})")
    ax.set_xlabel("Value")
    ax.set_ylabel("Density")
    ax.set_title("Histogram and fitted Gamma distribution")
    ax.legend()
    fig.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
