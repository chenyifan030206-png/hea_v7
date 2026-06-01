"""
Configuration management for SHAP code pool.
Supports YAML/JSON config files with sensible defaults.
"""
import os, json, yaml

# Default style configuration — can be overridden by config file
DEFAULT_STYLE = {
    "bar_color": "#D97A7A",
    "bar_edge": "#B95D61",
    "bar_alpha": 0.72,
    "trend_color": "#555555",
    "median_color": "#8A939B",
    "zero_color": "#D5D8DC",
    "transition_color": "#C44E52",
    "navy": "#1A2E3F",
    "gray": "#6C757D",
    "shap_cmap_colors": ["#2166AC","#92C5DE","#F7F7F7","#F4A582","#B35806"],
    "point_size_beeswarm": 10,
    "point_alpha_beeswarm": 0.84,
    "point_size_dependence": 5,
    "point_alpha_dependence": 0.62,
    "bar_height": 0.44,
    "beeswarm_amplitude": 0.34,
    "beeswarm_bins": 80,
    "trend_n_bins": 20,
    "font_sizes": {"title": 9, "axis_label": 7.5, "tick": 6.2, "legend": 5.2, "bar_anno": 4.8, "dep_label": 6.0},
}

DEFAULT_CONFIG = {
    "project_root": ".",
    "task_name": "HV-high",
    "evidence_line": "strengthening_benefit",
    "task_id": None,  # internal task identifier; derived from task_name if not set
    "model_path": None,
    "X_data_path": None,
    "shap_values_path": None,
    "recompute_from_frozen_model": False,
    "feature_group_map_path": None,
    "label_map_path": None,
    "include_groups": ["composition","physical_descriptor","active_thermo","mechanism_proxy"],
    "exclude_groups": ["context"],
    "top_n_features": 10,
    "dependence_features": None,  # list of feature labels or indices; None = top N
    "dependence_grid": "2x2",     # "2x2" or "3x2"
    "output_dir": "./output",
    "dpi": 1200,
    "formats": ["svg","pdf","png"],
    "n_explain_samples": 1500,
    "random_state": 42,
    "figure_width": 10.8,
    "figure_height": 6.6,
    "style": DEFAULT_STYLE,
}

def load_config(config_path):
    """Load configuration from YAML or JSON file.

    Parameters:
        config_path (str): Path to .yaml or .json config file.

    Returns:
        dict: Merged configuration (defaults + file overrides).
    """
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Config file not found: {config_path}")
    with open(config_path, 'r', encoding='utf-8') as f:
        if config_path.endswith('.yaml') or config_path.endswith('.yml'):
            file_cfg = yaml.safe_load(f) or {}
        else:
            file_cfg = json.load(f)
    # Deep merge (simple: top-level only for style)
    cfg = dict(DEFAULT_CONFIG)
    for k, v in file_cfg.items():
        if k == "style" and isinstance(v, dict):
            merged_style = dict(DEFAULT_STYLE)
            merged_style.update(v)
            cfg["style"] = merged_style
        else:
            cfg[k] = v
    return cfg

def resolve_paths(cfg):
    """Resolve relative paths to absolute using project_root.

    Parameters:
        cfg (dict): Configuration dict with project_root.

    Returns:
        dict: Configuration with resolved absolute paths.
    """
    root = os.path.abspath(cfg["project_root"])
    for key in ["model_path","X_data_path","shap_values_path",
                "feature_group_map_path","label_map_path","output_dir"]:
        if cfg.get(key) and not os.path.isabs(cfg[key]):
            cfg[key] = os.path.join(root, cfg[key])
    cfg["_resolved_root"] = root
    return cfg

def get_task_id(cfg):
    """Map task_name to internal task_id if not explicitly set."""
    if cfg.get("task_id"): return cfg["task_id"]
    mapping = {
        "HV-high": "performance_hv_high_cls",
        "HV-regression": "performance_hv_regression",
        "YS-high": "performance_ys_high_cls",
        "UTS-high": "performance_uts_high_cls",
        "EL-good": "performance_elong_good_cls",
        "phase-risk": "phase_risk_internal",
    }
    return mapping.get(cfg["task_name"], cfg["task_name"])
