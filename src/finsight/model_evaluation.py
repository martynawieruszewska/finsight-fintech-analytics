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
