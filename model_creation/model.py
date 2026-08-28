from sklearn.model_selection import GridSearchCV
from sklearn.metrics import confusion_matrix, RocCurveDisplay
from typing import Dict, Any

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

def plot_conf_matrix(y, y_predict):
    """
        a helper function to modularize the plotting of the
        confusion matrix
    """

    conf_mat = confusion_matrix(y, y_predict)

    fig, ax = plt.subplots()

    sns.heatmap(conf_mat, annot=True, cmap='flare', ax=ax, fmt='',
                xticklabels=['Did Not Land', 'Landed'], yticklabels=['Did Not Land', 'Landed'])
    ax.set_xlabel('Predicted Labels')
    ax.set_ylabel('Actual Labels')
    ax.set_title('Confusion Matrix')
    plt.tight_layout()


def grid_search(pipeline: Any, 
                params: Dict[str, list], 
                cv,
                X_train, y_train, y_test, X_test):

    """
        a helper function to modularize the grid search and
        hyperparameter tuning of models
    """

    model_search = GridSearchCV(
        estimator=pipeline,
        param_grid=params,
        cv=cv,
        verbose=2,
        scoring='precision'
    )

    model_search.fit(X_train, y_train)

    test_score = model_search.score(X_test, y_test)
    yhat = model_search.predict(X_test)

    print("Tuned HyperParameters:", model_search.best_params_)
    print(f"Test Score: {test_score:.3f}")
    print(f"Accuracy: {np.round(model_search.best_score_, 3)}")

    return yhat, model_search.best_estimator_

def roc_curve_display(model: Any, X_test, y_test, name: str):

    """
        this helper function is used to display the
        ROC - AUC Score Curve
    """
    fig, ax = plt.subplots()

    roc_curve = RocCurveDisplay.from_estimator(model, X_test, y_test, ax=ax, name=name)

    ax.plot([0, 1], [0, 1], 'k--', label='Random Guess')
    ax.set_title('ROC Curve')
    plt.tight_layout()