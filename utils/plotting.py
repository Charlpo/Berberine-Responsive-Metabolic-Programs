"""Plot reference lines and horizontal uncertainty intervals."""

import numpy as np


def clean(a, zero=False):
    """Set tick padding and optionally draw a horizontal zero line."""
    if zero:
        a.axhline(0, color="#B7BEC6", lw=0.7, zorder=0)
    a.tick_params(pad=3)


def ranges(a, values, lows, highs, y, color, marker="o", size=5, open=False):
    """Plot estimates with horizontal intervals from supplied endpoints."""
    a.errorbar(
        values,
        y,
        xerr=[np.asarray(values) - lows, highs - np.asarray(values)],
        fmt=marker,
        ms=size,
        color=color,
        mfc="white" if open else color,
        mec=color,
        mew=1,
        capsize=3,
        elinewidth=1.1,
        capthick=1.1,
        zorder=4,
    )
