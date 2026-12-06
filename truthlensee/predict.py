
"""TruthLens model prediction module."""

from pathlib import Path

import joblib
import numpy as np

ROOT = Path(__file__).resolve().parent

MODEL_FILES = {
    "Logistic Regression": "lr_original.joblib",
    "SVM": "svm_model.joblib",
    "Random Forest": "random_forest.joblib",
}

IFND_FILE = "ifnd_text_model.joblib"

LABELS = {0: "REAL", 1: "FAKE"}

_CACHE = {}
_IFND_CACHE = None


def _find(filename):
    """Look in models/ first, then next to this file."""
    for folder in (ROOT / "models", ROOT):
        if (folder / filename).exists():
            return folder / filename
    return None


def load_models():
    """Load the three existing WELFake models."""
    for name, filename in MODEL_FILES.items():
        if name in _CACHE:
            continue

        path = _find(filename)
        if path is not None:
            _CACHE[name] = joblib.load(path)

    return dict(_CACHE)


def load_ifnd_model():
    """Load the IFND pipeline and its validation-selected threshold."""
    global _IFND_CACHE

    if _IFND_CACHE is None:
        path = _find(IFND_FILE)

        if path is not None:
            artifact = joblib.load(path)

            _IFND_CACHE = {
                "pipeline": artifact["pipeline"],
                "threshold": float(artifact["threshold"]),
            }

    return _IFND_CACHE


def models_available():
    """Check whether the three original models are available."""
    return len(load_models()) == len(MODEL_FILES)


def predict_all(text):
    """Predict with the available WELFake models and IFND model."""
    if not text or not text.strip():
        raise ValueError("Please enter some news text.")

    models = load_models()
    if not models:
        raise FileNotFoundError("No trained models were found.")

    rows = []

    # Existing WELFake models
    for name, model in models.items():
        clf = model.named_steps["clf"]
        classes = list(clf.classes_)
        fake_index = classes.index(1)

        if hasattr(clf, "predict_proba"):
            p_fake = float(model.predict_proba([text])[0, fake_index])
            score_type = "probability"
        else:
            decision = float(model.decision_function([text])[0])
            margin = decision if classes[1] == 1 else -decision
            p_fake = float(
                1 / (1 + np.exp(-np.clip(margin, -50, 50)))
            )
            score_type = "uncalibrated_score"

        label = "FAKE" if p_fake >= 0.5 else "REAL"

        rows.append({
            "model": name,
            "label": label,
            "p_fake": p_fake,
            "confidence": max(p_fake, 1 - p_fake),
            "score_type": score_type,
        })

    # New IFND model
    ifnd = load_ifnd_model()

    if ifnd is not None:
        pipe = ifnd["pipeline"]
        threshold = ifnd["threshold"]

        p_fake = float(pipe.predict_proba([text])[0, 1])
        label = "FAKE" if p_fake >= threshold else "REAL"

        rows.append({
            "model": "IFND Logistic Regression",
            "label": label,
            "p_fake": p_fake,
            "confidence": max(p_fake, 1 - p_fake),
            "score_type": "probability",
            "threshold": threshold,
        })

    return rows


MIXED_BELOW = 0.70


def summarize(rows):
    """Majority vote across available models."""
    fake_n = sum(r["label"] == "FAKE" for r in rows)

    label = "FAKE" if fake_n > len(rows) / 2 else "REAL"
    agree = fake_n if label == "FAKE" else len(rows) - fake_n

    calibrated = [
        r for r in rows
        if r["score_type"] == "probability"
    ] or rows

    conf = float(np.mean([
        r["confidence"] if r["label"] == label
        else 1 - r["confidence"]
        for r in calibrated
    ]))

    if conf < MIXED_BELOW:
        label = "MIXED"

    return label, conf, agree, len(rows), len(calibrated)


def explain_logreg(text, k=8):
    """Words pushing WELFake Logistic Regression toward FAKE or REAL."""
    pipe = load_models().get("Logistic Regression")

    if pipe is None:
        return [], []

    tfidf = pipe.named_steps["tfidf"]
    clf = pipe.named_steps["clf"]

    X = tfidf.transform([text])
    terms = tfidf.get_feature_names_out()
    idx = X.nonzero()[1]

    contrib = (
        np.asarray(X[0, idx].toarray()).ravel()
        * clf.coef_[0][idx]
    )

    order = np.argsort(contrib)

    fake_terms = [
        (terms[idx[i]], float(contrib[i]))
        for i in order[::-1][:k]
        if contrib[i] > 0
    ]

    real_terms = [
        (terms[idx[i]], float(contrib[i]))
        for i in order[:k]
        if contrib[i] < 0
    ]

    return fake_terms, real_terms
