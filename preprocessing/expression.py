"""Normalize count matrices and decode HDF5 annotation columns."""

import h5py
import numpy as np


def normalize_log_cpm(counts, pseudocount=1.0):
    """Return log2(CPM + pseudocount) for a gene-by-sample count table."""
    library = counts.sum(axis=0)
    if (library <= 0).any():
        raise ValueError("Empty library")
    return np.log2(counts.div(library, axis=1) * 1e6 + pseudocount)


def read_hdf_column(group, name):
    """Read strings or decode the categories and codes of an HDF5 column."""
    data = group[name]
    if isinstance(data, h5py.Group):
        return data["categories"][:].astype(str)[data["codes"][:]]
    return data[:].astype(str)


def normalize_nuclei_cp10k(counts):
    """Return log1p(CP10k) for sparse nucleus-by-gene integer UMI counts."""
    x = counts.tocsr(copy=True)
    x.eliminate_zeros()
    assert (x.data >= 0).all() and np.allclose(x.data, np.rint(x.data))
    lib = np.asarray(x.sum(axis=1)).ravel()
    assert (lib > 0).all()
    norm = x.multiply(1e4 / lib[:, None]).tocsr()
    norm.data = np.log1p(norm.data)
    return norm
