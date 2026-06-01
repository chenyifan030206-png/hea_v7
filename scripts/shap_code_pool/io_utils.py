"""
I/O utilities: directory creation, figure saving, table reading, JSON/CSV writing.
All output paths must be explicitly passed. Never modifies source data.
"""
import os, json, csv, pandas as pd, matplotlib.pyplot as plt

def ensure_dir(path):
    """Create directory if it doesn't exist."""
    os.makedirs(path, exist_ok=True)

def save_figure_all_formats(fig, output_stem, formats=None, dpi=1200):
    """Save matplotlib figure in multiple formats.

    Parameters:
        fig: matplotlib Figure.
        output_stem (str): Full path without extension (e.g., '/path/to/fig_v1').
        formats (list): ['svg','pdf','png'].
        dpi (int): PNG resolution.

    Returns:
        list: Paths of saved files.
    """
    if formats is None: formats = ["svg","pdf","png"]
    ensure_dir(os.path.dirname(output_stem))
    paths = []
    for fmt in formats:
        dpi_val = dpi if fmt == "png" else 300
        suffix = f"_{dpi}dpi" if fmt == "png" else ""
        path = f"{output_stem}{suffix}.{fmt}"
        fig.savefig(path, dpi=dpi_val, bbox_inches="tight", facecolor="white", edgecolor="none")
        paths.append(path)
    plt.close(fig)
    for p in paths:
        print(f"  Saved: {p}")
    return paths

def write_json(obj, path):
    """Write object as JSON."""
    ensure_dir(os.path.dirname(path))
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
    print(f"  Wrote: {path}")

def write_csv(df, path):
    """Write DataFrame as CSV."""
    ensure_dir(os.path.dirname(path))
    df.to_csv(path, index=False)
    print(f"  Wrote: {path}")

def read_table(path):
    """Read CSV or Parquet table."""
    if path.endswith('.parquet'):
        return pd.read_parquet(path)
    return pd.read_csv(path)
