import numpy as np
import pandas as pd
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score


# Model evaluation
def evaluate_model(model, X, y, experiment):
    y_pred = model.predict(X)
    recall = recall_score(y, y_pred)
    precision = precision_score(y, y_pred)
    f1 = f1_score(y, y_pred)
    conf_matrix = confusion_matrix(y, y_pred)

    evaluation = {
        "experiment": experiment,
        "recall": recall,
        "precision": precision,
        "f1": f1,
        "confusion_matrix": conf_matrix,
    }

    return evaluation


# Combine evaluation results into a comparison table
def results_to_frame(results):
    return (
        pd.DataFrame(results).drop(columns="confusion_matrix").set_index("experiment")
    )

# Precision and recall when only the top share of transactions (the alert budget) is flagged
def precision_recall_at_budget(y_true, scores, budget):
    if not 0 < budget <= 1:
        raise ValueError("budget must be in the interval (0, 1].")

    y_true = np.asarray(y_true, dtype=bool)
    scores = np.asarray(scores)

    n_alerts = max(1, round(budget * len(scores)))

    top_indices = np.argsort(-scores, kind="stable")[:n_alerts]

    true_positives = int(y_true[top_indices].sum())
    total_fraud = int(y_true.sum())

    return {
        "n_alerts": n_alerts,
        "precision": true_positives / n_alerts,
        "recall": true_positives / total_fraud if total_fraud else float("nan"),
    }
