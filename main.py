#!/usr/bin/env python3
"""Seaborn object-api demo.

This small script demonstrates the seaborn "object" API (seaborn 0.12+).
It loads the example "tips" dataset and overlays a histogram and KDE
using seaborn.objects. The script is intentionally minimal.
Run with: python main.py
"""

from __future__ import annotations
try:
    import seaborn as sns
    from seaborn import objects as so

    # Ensure seaborn is new enough to provide the object API (seaborn 0.12+)
    _sv = getattr(sns, "__version__", "0")
    try:
        _major, _minor = [int(x) for x in _sv.split(".")[:2]]
    except Exception:
        _major, _minor = 0, 0

    if _major == 0 and _minor < 12:
        import sys
        print(f"Seaborn version {_sv!s} detected. This script requires seaborn>=0.12 (object API).")
        print("Install it with:")
        print("    python -m pip install 'seaborn>=0.12'")
        sys.exit(1)

except Exception as exc:
    import sys
    print("This script requires the 'seaborn' package (version 0.12+). Install it with:")
    print("    python -m pip install 'seaborn>=0.12'")
    print()
    print("Original import error:", exc)
    sys.exit(1)


def main() -> None:
    """Load example data and show a histogram with an overlaid KDE using the object API."""
    df = sns.load_dataset("tips")

    # Create a Plot with total_bill on the x-axis and color by time of day.
    p = so.Plot(df, x="total_bill", color="time")

    # Add a histogram and a kernel density estimate (KDE) layer.
    p = p.add(so.Hist(bins=25), alpha=0.6)
    p = p.add(so.KDE(), linewidth=2)

    # Render the figure.
    p.show()


if __name__ == "__main__":
    main()
