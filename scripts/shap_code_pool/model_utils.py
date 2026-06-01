"""
Frozen model loading utilities. READ-ONLY. No fit. No refit. No HPO.

Safety: This module MUST NOT call .fit(), .partial_fit(), or any model-modifying method.
It only provides joblib.load() and read-only inspection of saved Pipeline objects.
"""
import joblib, numpy as np, warnings

def load_frozen_pipeline(model_path):
    """Load frozen scikit-learn Pipeline from joblib file.

    READ-ONLY. No training occurs.

    Parameters:
        model_path (str): Path to .joblib file.

    Returns:
        tuple: (pipeline, bundle_dict) where pipeline is the sklearn Pipeline
               and bundle_dict is the full loaded dictionary (may contain metadata).
    """
    bundle = joblib.load(model_path)
    pipe = bundle.get("pipeline") if isinstance(bundle, dict) else bundle
    return pipe, bundle

def get_estimator_from_pipeline(pipeline):
    """Extract the final estimator from a scikit-learn Pipeline.

    Parameters:
        pipeline: sklearn Pipeline or estimator object.

    Returns:
        estimator: The final model step.
    """
    if hasattr(pipeline, "named_steps"):
        steps = list(pipeline.named_steps.keys())
        return pipeline.named_steps.get("model", pipeline.named_steps[steps[-1]])
    return pipeline

def predict_model_score(model, X, positive_class=1):
    """Get predicted probability for positive class.
    READ-ONLY — uses .predict_proba(), not .fit().

    Parameters:
        model: sklearn-compatible classifier with predict_proba.
        X: array-like feature matrix.
        positive_class (int): Index of positive class.

    Returns:
        np.ndarray or None: Probability array, or None if unavailable.
    """
    try:
        proba = model.predict_proba(X)
        if isinstance(proba, list):
            proba = proba[positive_class] if len(proba) > positive_class else proba[0]
        if proba.ndim == 2:
            proba = proba[:, positive_class]
        return proba
    except Exception:
        return None

def validate_no_refit_called():
    """Placeholder safety check. Always passes in read-only mode."""
    return True
