"""Unstratified paired bootstrap intervals for fixed predictions."""

import numpy as np


def paired_percentile_interval(
    observed, predicted, metric, *, seed, repeats=2000
):
    """Return the 2.5th and 97.5th percentiles over paired draws."""
    y, p = np.asarray(observed), np.asarray(predicted)
    if y.ndim != 1 or y.shape != p.shape or len(y) < 2 or repeats < 1:
        raise ValueError(
            "Provide aligned vectors with at least two pairs "
            "and positive repeats."
        )
    rng = np.random.default_rng(seed)
    draws = rng.integers(len(y), size=(repeats, len(y)))
    values = np.stack([metric(y[ix], p[ix]) for ix in draws])
    return np.nanquantile(values, [.025, .975], axis=0)
