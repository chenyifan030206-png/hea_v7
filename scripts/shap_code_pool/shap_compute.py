"""
SHAP computation utilities. Works on frozen TreeExplainer models only.
Recomputing SHAP is allowed ONLY for explanation (read-only), never for model modification.

Safety: Uses shap.TreeExplainer which provides exact SHAP for tree ensembles.
No randomness from background sampling. Deterministic given fixed model + fixed X.
"""
import shap, numpy as np, warnings

def compute_tree_shap(model, X, task_type="classification"):
    """Compute exact Tree SHAP values on frozen model.

    READ-ONLY. No .fit(). No training.

    Parameters:
        model: sklearn tree ensemble classifier/regressor.
        X: array-like feature matrix (preprocessed).
        task_type (str): "classification" or "regression".

    Returns:
        np.ndarray: SHAP values. Shape (n_samples, n_features) or (n_samples, n_features, n_classes).
    """
    explainer = shap.TreeExplainer(model)
    raw = explainer.shap_values(X)
    return raw

def get_positive_class_shap(raw_shap):
    """Extract positive-class SHAP values from raw TreeExplainer output.

    Parameters:
        raw_shap: Output from TreeExplainer.shap_values().
                  Can be list of 2 arrays, (n, f, 2) array, or (n, f) array.

    Returns:
        np.ndarray: SHAP values for positive class, shape (n_samples, n_features).
    """
    if isinstance(raw_shap, list):
        return raw_shap[1] if len(raw_shap) > 1 else raw_shap[0]
    if raw_shap.ndim == 3:
        return raw_shap[:, :, 1]
    return raw_shap

def get_expected_value(explainer, positive_class=1):
    """Extract base (expected) value from explainer.

    Parameters:
        explainer: shap.TreeExplainer instance.
        positive_class (int): Class index.

    Returns:
        float: Expected value.
    """
    ev = explainer.expected_value
    if isinstance(ev, (list, np.ndarray)):
        return float(ev[positive_class]) if len(np.atleast_1d(ev)) > positive_class else float(ev)
    return float(ev)

def sample_explanation_rows(X, n=1500, random_state=42):
    """Sample rows for SHAP explanation (deterministic with fixed random_state).

    Parameters:
        X: pandas DataFrame.
        n (int): Number of samples.
        random_state (int): Seed for reproducibility.

    Returns:
        pd.DataFrame: Sampled rows.
    """
    return X.sample(n=min(n, len(X)), random_state=random_state).copy()
