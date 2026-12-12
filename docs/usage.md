# Usage

Install the dependencies from the [repository root](../README.md#installation). The modules accept caller-provided files, arrays or table objects.

| Module | Entry point | Input and output |
|---|---|---|
| `preprocessing/download_geo.py` | `python preprocessing/download_geo.py URL FILE` | An HTTP(S) gzip endpoint that supports byte ranges and an output path whose parent exists. Saves a validated gzip file. Use a dedicated output path for each download. |
| `preprocessing/geo.py` | `series(path)` | Gzipped GEO series file. Returns the source lines, parsed sample fields and GSM-indexed metadata. |
| `preprocessing/geo.py` | `table(text, kind)`, `platform_annotation(path)` | A named table in SOFT text or a gzipped GEO platform annotation. Returns a DataFrame indexed by the first table column or a probe-indexed Series, respectively. |
| `preprocessing/gene_mapping.py` | `symbol_mapping`, `genes_by_id`, `orthologs` | Ensembl annotation TSV, expression indexed by gene identifiers, or a six-column mouse–human orthology TSV. `genes_by_id` returns the median-collapsed expression table and per-input mapping. `orthologs` returns confidence-1 one-to-one pairs and optionally writes a TSV. |
| `preprocessing/expression.py` | `normalize_log_cpm`, `normalize_nuclei_cp10k`, `read_hdf_column` | A gene-by-sample count table, a sparse nucleus-by-gene UMI matrix, or an open HDF5 group and column name, respectively. Both count transforms require positive library sizes. |
| `utils/plotting.py` | `clean`, `ranges` | Matplotlib axes and user-supplied estimates and interval endpoints. These functions modify the axes in place. |

`classification_metrics(y, p, threshold)` takes aligned binary labels and scores and requires both classes. Predictions equal to the threshold count as positive. The return order is AUROC, average precision, balanced accuracy, sensitivity, specificity, F1, TN, FP, FN and TP.

`regression_metrics(y, p)` takes aligned numeric arrays with nonconstant observed outcomes for R². The return order is R², MAE, RMSE, Spearman correlation, mean signed prediction bias (`mean(p - y)`), and the sample standard deviation **of the predictions `p`**, computed with `ddof=1`.

`paired_percentile_interval(observed, predicted, metric, *, seed, repeats=2000)` applies an **ordinary unstratified paired percentile bootstrap** to aligned one-dimensional vectors of fixed observations and predictions. Each draw resamples rows with replacement, keeping each observation and prediction together. The function returns the 2.5th and 97.5th percentiles of the bootstrap metric, ignoring NaNs in the percentile calculation. Supply independent units at the level of inference. The study's stratified and donor-level bootstrap procedures are covered by the controlled analysis materials.

The download helper was checked offline by reassembling a saved GEO gzip file using simulated HTTP byte-range responses. Live GEO download behavior has yet to be tested.
