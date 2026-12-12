# Berberine-Responsive Metabolic Programs

Research resources accompanying **“Integrative Time-Resolved Transcriptomics, Human Single-Nucleus Atlases, and Biologically Guided Machine Learning Reveal Berberine-Responsive Metabolic Programs in Adipocytes.”**

The study combines time-resolved berberine perturbation data, human adipose single-nucleus atlases, and biologically guided machine learning to characterize the transcriptional response in adipocytes. This repository provides reusable tools for working with source data and evaluating fixed predictions.

## Repository structure

| Directory | Contents |
|---|---|
| [data/](data/) | Index of 11 public dataset records |
| [preprocessing/](preprocessing/) | GEO download and parsing, probe annotation, gene mapping, and expression normalization |
| [evaluation/](evaluation/) | Binary classification and regression metrics, plus unstratified paired bootstrap intervals |
| [utils/](utils/) | Plotting helpers for reference lines and uncertainty intervals |
| [docs/](docs/) | Usage instructions and source data terms |

## Installation

Use Python 3.12 and run the following command from the repository root.

```bash
python -m pip install -r requirements.txt
```

For Conda, run `conda env create -f environment.yml` and activate the `berberine-research-resources` environment. Function inputs and return values are documented in the [usage guide](docs/usage.md).

## Data and code availability

Retrieve the public inputs from the [dataset index](data/dataset_manifest.tsv). It links to NCBI GEO and the Broad Institute Single Cell Portal. GSE245948 was used only to assess phenotype availability. Consult the [source and reuse notes](docs/data_sources.md) before redistributing downloaded files.

The code here covers general preprocessing, evaluation, and plotting. The study's frozen statistics accompany the manuscript as supplementary data. Fuller analysis and figure-generation resources can be requested from the authors through controlled access during peer review, subject to source conditions. A broader release is planned following publication and rights-holder approval.
