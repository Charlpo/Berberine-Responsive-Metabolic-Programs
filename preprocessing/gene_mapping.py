"""Map gene symbols and filter one-to-one orthologs."""

import pandas as pd


def symbol_mapping(annotation_path):
    """Map symbols to unique Ensembl IDs from an annotation TSV."""
    source = pd.read_csv(
        annotation_path, sep="\t", usecols=["Gene stable ID", "Gene name"]
    ).dropna().drop_duplicates()
    source = source.loc[
        ~source["Gene name"].duplicated(False)
        & ~source["Gene stable ID"].duplicated(False)
    ]
    return source.set_index("Gene name")["Gene stable ID"]


def genes_by_id(expression, annotation_path):
    """Return expression collapsed by identifier median and the mapping."""
    mapping = symbol_mapping(annotation_path)
    known = expression.index.to_series().map(mapping)
    is_ens = expression.index.str.fullmatch(r"ENSG\d+(?:\.\d+)?")
    known.loc[is_ens] = expression.index[is_ens].str.split(".").str[0]
    key = known.fillna("SYMBOL:" + expression.index.to_series())
    return expression.groupby(key).median(), known


def orthologs(input_path, output_path=None):
    """Filter a six-column TSV for unique confidence-1 mouse–human pairs."""
    o = pd.read_csv(input_path, sep="\t").fillna("")
    o.columns = [
        "mouse_ensembl",
        "mouse_symbol",
        "human_ensembl",
        "human_symbol",
        "orthology_type",
        "confidence",
    ]
    o = o[
        (o.orthology_type == "ortholog_one2one")
        & (pd.to_numeric(o.confidence, errors="coerce") == 1)
    ].drop_duplicates()
    o = o[
        ~o.mouse_ensembl.duplicated(False) & ~o.human_ensembl.duplicated(False)
    ]
    if output_path is not None:
        o.to_csv(output_path, sep="\t", index=False)
    return o
