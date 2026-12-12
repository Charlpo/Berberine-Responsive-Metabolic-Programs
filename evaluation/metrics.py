"""Metrics for binary classification and continuous predictions."""

import numpy as np
from scipy import stats
from sklearn.metrics import (
    average_precision_score,
    confusion_matrix,
    roc_auc_score,
)


def classification_metrics(y, p, threshold):
    """Return ranking metrics, threshold metrics and confusion counts."""
    tn, fp, fn, tp = confusion_matrix(y, p >= threshold, labels=[0, 1]).ravel()
    sens = tp / (tp + fn)
    sp = tn / (tn + fp)
    return np.array([
        roc_auc_score(y, p),
        average_precision_score(y, p),
        (sens + sp) / 2,
        sens,
        sp,
        2 * tp / max(1, 2 * tp + fp + fn),
        tn,
        fp,
        fn,
        tp,
    ])


def regression_metrics(y, p):
    """Return accuracy, rank correlation, prediction bias and prediction SD."""
    e = y - p
    var = np.sum((y - y.mean()) ** 2)
    return np.array([
        1 - np.sum(e**2) / var,
        np.mean(abs(e)),
        np.sqrt(np.mean(e**2)),
        stats.spearmanr(y, p).statistic,
        np.mean(p - y),
        np.std(p, ddof=1),
    ])
