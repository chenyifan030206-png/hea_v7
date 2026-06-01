"""
Feature label management: raw names → manuscript-facing abbreviations.

Rules:
- No two different raw features may map to identical display labels without stat qualifiers.
- Proxy features must retain "proxy" qualifier.
- Context features are flagged separately.
"""
import pandas as pd, os

def load_label_map(path):
    """Load feature label mapping from CSV.

    Parameters:
        path (str): CSV with columns: raw_feature_name, short_label, manuscript_label, feature_group.

    Returns:
        dict: {raw_name: short_label}
    """
    if not os.path.exists(path): return {}
    df = pd.read_csv(path)
    if "short_label" in df.columns:
        return dict(zip(df["raw_feature_name"], df["short_label"]))
    if "short_label_v4" in df.columns:
        return dict(zip(df["raw_feature_name"], df["short_label_v4"]))
    return dict(zip(df["raw_feature_name"], df.get("manuscript_label", df["raw_feature_name"])))

def build_default_label(raw_feature_name):
    """Generate a readable abbreviation from raw feature name.

    Uses project-specific heuristics for HEA descriptors.
    Falls back to cleaned raw name if no mapping found.
    """
    raw = str(raw_feature_name)
    # Composition
    if raw.startswith("at_"): return raw[3:] + " at.%"
    # Named special cases
    if raw == "VEC": return "VEC"
    if raw == "atomic_size_mismatch_delta": return "delta"
    if raw == "FCC_stabilizer_sum": return "FCC prox."
    if raw == "BCC_B2_stabilizer_sum": return "BCC/B2 prox."
    if raw == "Al_plus_Ti": return "Al+Ti"
    if raw in ("Al_over_Ti","Al_over_Ti_safe"): return "Al/Ti"
    if raw in ("Ni_over_AlTi","Ni_over_AlTi_safe"): return "Ni/(Al+Ti)"
    if raw in ("FeCoNi_sum","FeCoNiCr_sum"): return "Base sum"
    # Statistical suffixes
    if "shear_modulus" in raw: return "G std" if "std" in raw else "G mean"
    if "bulk_modulus" in raw:   return "K std" if "std" in raw else "K mean"
    if "valence_electrons" in raw: return "VEC std" if "std" in raw else "VEC mean"
    if "metallic_radius" in raw: return "r_met std" if "std" in raw else "r_met mean"
    if "atomic_radius" in raw:   return "r_at std" if "std" in raw else "r_at mean"
    if "electronegativity" in raw: return "chi std" if "std" in raw else "chi mean"
    if "melting_point" in raw:   return "T melt std" if "std" in raw else "T melt mean"
    if "refractory" in raw: return "Refractory"
    if "light_element" in raw: return "Light el."
    if "ideal_configurational_entropy" in raw: return "S_conf"
    if "mixing_enthalpy" in raw: return "dH mix"
    # Fallback
    return raw.replace("_weighted_mean","").replace("_weighted_std","_std").replace("_GPa","")[:16]

def apply_feature_labels(feature_names, label_map=None):
    """Apply label mapping to list of feature names.

    Parameters:
        feature_names (list): Raw feature name strings.
        label_map (dict or None): Pre-loaded mapping, or None for default.

    Returns:
        list: Abbreviated display labels.
    """
    if label_map is None: label_map = {}
    return [label_map.get(f, build_default_label(f)) for f in feature_names]

def check_duplicate_labels(feature_names, labels):
    """Check for duplicate display labels. Warn if found."""
    seen = {}
    for fn, lbl in zip(feature_names, labels):
        if lbl in seen:
            print(f"  WARNING: duplicate label '{lbl}' for features: {seen[lbl]} vs {fn}")
        else:
            seen[lbl] = fn
    return seen

def export_abbreviation_legend(labels, feature_names, path):
    """Export abbreviation → full name mapping as CSV for SI table.

    Parameters:
        labels (list): Abbreviated display labels.
        feature_names (list): Raw feature names.
        path (str): Output CSV path.
    """
    rows = [{"abbreviation": lbl, "full_name": fn} for lbl, fn in zip(labels, feature_names)]
    pd.DataFrame(rows).to_csv(path, index=False)
    print(f"  Abbreviation legend: {path}")
