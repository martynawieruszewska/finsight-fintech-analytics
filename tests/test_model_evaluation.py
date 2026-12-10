import numpy as np
import pytest

from finsight.model_evaluation import precision_recall_at_budget


def test_budget_flags_transactions_with_highest_scores():
    y_true = [0, 1, 0, 0, 1, 0, 0, 0, 0, 0]
    scores = [0.1, 0.9, 0.2, 0.3, 0.8, 0.4, 0.05, 0.15, 0.25, 0.35]

    result = precision_recall_at_budget(y_true, scores, budget=0.2)

    assert result["n_alerts"] == 2
    assert result["precision"] == 1.0
    assert result["recall"] == 1.0


def test_precision_and_recall_when_alerts_miss_some_fraud():
    y_true = [1, 0, 0, 1, 0, 0, 0, 0, 0, 0]
    scores = [0.9, 0.8, 0.1, 0.2, 0.3, 0.4, 0.05, 0.15, 0.25, 0.35]

    result = precision_recall_at_budget(y_true, scores, budget=0.2)

    assert result["precision"] == 0.5
    assert result["recall"] == 0.5


def test_ties_are_resolved_by_original_row_order():
    y_true = [0, 1, 0, 1]
    scores = [0.5, 0.5, 0.5, 0.5]

    result = precision_recall_at_budget(y_true, scores, budget=0.5)

    assert result["precision"] == 0.5
    assert result["recall"] == 0.5


def test_budget_is_not_inflated_by_floating_point_error():
    result = precision_recall_at_budget([0] * 99 + [1], list(range(100)), budget=0.07)

    assert result["n_alerts"] == 7


def test_recall_is_undefined_without_fraud():
    result = precision_recall_at_budget([0, 0, 0, 0], [0.1, 0.2, 0.3, 0.4], budget=0.5)

    assert result["precision"] == 0.0
    assert np.isnan(result["recall"])


@pytest.mark.parametrize("budget", [0, -0.1, 1.5])
def test_invalid_budget_raises(budget):
    with pytest.raises(ValueError):
        precision_recall_at_budget([0, 1], [0.1, 0.9], budget=budget)