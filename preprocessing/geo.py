"""Read GEO series metadata, SOFT tables and probe annotations."""

import csv
import gzip
import io
import re

import pandas as pd


def series(path):
    """Return source lines, sample fields and GSM-indexed metadata."""
    with gzip.open(path, "rt", encoding="utf8", errors="replace") as handle:
        lines = handle.read().splitlines()
    fields = {}
    for row in csv.reader(lines, delimiter="\t"):
        if row and row[0].startswith("!Sample_"):
            fields.setdefault(row[0][8:], []).append(row[1:])
    gos = fields["geo_accession"][0]
    meta = pd.DataFrame(index=pd.Index(gos, name="gsm"))
    for key in [
        "title",
        "source_name_ch1",
        "platform_id",
        "description",
        "supplementary_file",
        "instrument_model",
    ]:
        if key in fields:
            meta[key] = fields[key][0]
    for row in (
        fields.get("characteristics_ch1", []) + fields.get("relation", [])
    ):
        for gsm, value in zip(gos, row):
            if ": " in value:
                key, val = value.split(": ", 1)
                meta.loc[gsm, key.lower()] = val
    return lines, fields, meta


def table(text, kind):
    """Read a named SOFT table, using its first column as the index."""
    return pd.read_csv(
        io.StringIO(
            text.split(f"!{kind}_table_begin")[1]
            .split(f"!{kind}_table_end")[0]
            .strip()
        ),
        sep="\t",
        index_col=0,
    )


def platform_annotation(path):
    """Return probe-indexed gene symbols from a gzip platform annotation."""
    with gzip.open(path, "rt", encoding="utf8", errors="replace") as handle:
        text = handle.read()
    frame = pd.read_csv(
        io.StringIO(
            "".join(
                line + "\n"
                for line in text.splitlines()
                if not line.startswith(("#", "!", "^"))
            )
        ),
        sep="\t",
        dtype=str,
        low_memory=False,
    )
    candidates = [
        col for col in frame
        if re.sub(r"[^a-z]", "", col.lower()) in {"genesymbol", "symbol"}
    ]
    if candidates:
        return frame.set_index("ID")[candidates[0]].str.strip()
    assignment = next(col for col in frame if col.lower() == "gene_assignment")
    symbols = frame[assignment].str.split("///").map(
        lambda xs: sorted({x.split("//")[1].strip() for x in xs if "//" in x})
        if isinstance(xs, list)
        else []
    )
    return pd.Series(
        [sym[0] if len(sym) == 1 else None for sym in symbols], index=frame.ID
    )
