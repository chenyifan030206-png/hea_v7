"""
Feature group filtering for SHAP visualization.

IMPORTANT: Filtering is for DISPLAY ONLY. Features are NOT deleted from frozen models.
No no-context model is trained. This is purely a visualization filter.

Default intrinsic groups: composition, physical_descriptor, active_thermo, mechanism_proxy.
Default excluded: context, test_temperature, processing, route, cast, anneal, missing flags.
"""
import numpy as np

INTRINSIC_GROUPS = {"composition","physical_descriptor","active_thermo","mechanism_proxy"}
CONTEXT_KEYWORDS = ["processing","process","temperature","cast","anneal","route","test_","missing_flag"]

def feature_group(name, group_map=None):
    """Classify a feature name into its descriptor group.

    Parameters:
        name (str): Raw feature name.
        group_map (dict or None): Pre-loaded {feature: group} mapping, or None for auto-detect.

    Returns:
        str: Group name.
    """
    if group_map and name in group_map:
        return group_map[name]
    low = str(name).lower()
    if low.startswith("at_") or low.startswith("at_frac_"):
        return "composition"
    if any(k in low for k in ["entropy","omega","enthalpy","thermo"]):
        return "active_thermo"
    if any(k in low for k in ["l12","b2","laves","sigma","feconicralti","al_over_ti","ni_over","stabilizer_sum"]):
        return "mechanism_proxy"
    if any(k in low for k in CONTEXT_KEYWORDS):
        return "context"
    return "physical_descriptor"

def get_intrinsic_mask(feature_names, group_map=None, include_groups=None):
    """Build boolean mask for intrinsic (alloy-design-relevant) features.

    Parameters:
        feature_names (list): Raw feature names.
        group_map (dict or None): Optional pre-loaded group mapping.
        include_groups (set or None): Groups to include. Default: INTRINSIC_GROUPS.

    Returns:
        np.ndarray: Boolean mask, True for intrinsic features.
    """
    if include_groups is None:
        include_groups = INTRINSIC_GROUPS
    groups = [feature_group(f, group_map) for f in feature_names]
    return np.array([g in include_groups for g in groups])

def filter_intrinsic(shap_values, X, feature_names, group_map=None):
    """Filter SHAP values and feature matrix to intrinsic features only.

    Parameters:
        shap_values (np.ndarray): (n_samples, n_features).
        X (pd.DataFrame): Feature matrix.
        feature_names (list): Feature names matching X columns.
        group_map (dict or None): Optional pre-loaded group mapping.

    Returns:
        tuple: (filtered_shap, filtered_X, filtered_names, filtered_groups, n_excluded).
    """
    mask = get_intrinsic_mask(feature_names, group_map)
    n_excluded = int((~mask).sum())
    groups = [feature_group(f, group_map) for f in feature_names]
    return (shap_values[:, mask], X.iloc[:, mask],
            [feature_names[i] for i in range(len(feature_names)) if mask[i]],
            [groups[i] for i in range(len(feature_names)) if mask[i]],
            n_excluded)

def audit_feature_filtering(feature_names, group_map=None):
    """Print audit of feature filtering: counts per group, excluded count.

    Parameters:
        feature_names (list): Raw feature names.
        group_map (dict or None): Optional pre-loaded group mapping.

    Returns:
        dict: Counts per group.
    """
    counts = {}
    for f in feature_names:
        g = feature_group(f, group_map)
        counts[g] = counts.get(g, 0) + 1
    print("  Feature group counts:")
    for g, c in sorted(counts.items()):
        flag = " [EXCLUDED]" if g not in INTRINSIC_GROUPS else ""
        print(f"    {g}: {c}{flag}")
    return counts
