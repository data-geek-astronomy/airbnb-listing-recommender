"""
ML ranking model for listing recommendations.
Uses XGBoost for predicting booking likelihood.
"""

import pickle
import os
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    roc_auc_score, precision_recall_curve, f1_score,
    confusion_matrix, roc_curve, accuracy_score
)
import xgboost as xgb
from config import XGB_PARAMS, TEST_SIZE, RANDOM_SEED, MODEL_DIR


class ListingRanker:
    """XGBoost-based listing ranking model."""

    def __init__(self):
        self.model = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.metrics = {}

    def train(self, X, y):
        """
        Train the ranking model.

        Args:
            X: Feature matrix
            y: Target labels (booked or not)
        """
        # Split data
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y,
            test_size=TEST_SIZE,
            random_state=RANDOM_SEED,
            stratify=y
        )

        # Train XGBoost
        self.model = xgb.XGBClassifier(
            **XGB_PARAMS,
            objective="binary:logistic",
            eval_metric="logloss"
        )

        self.model.fit(
            self.X_train, self.y_train,
            eval_set=[(self.X_test, self.y_test)],
            verbose=False
        )

        print("✓ Model trained successfully")

    def evaluate(self):
        """Evaluate model performance on test set."""
        y_pred = self.model.predict(self.X_test)
        y_pred_proba = self.model.predict_proba(self.X_test)[:, 1]

        # Metrics
        self.metrics = {
            "accuracy": accuracy_score(self.y_test, y_pred),
            "auc_roc": roc_auc_score(self.y_test, y_pred_proba),
            "precision": precision_recall_curve(self.y_test, y_pred_proba)[0][-1],
            "f1": f1_score(self.y_test, y_pred),
        }

        # Confusion matrix
        tn, fp, fn, tp = confusion_matrix(self.y_test, y_pred).ravel()
        self.metrics["true_positive_rate"] = tp / (tp + fn)
        self.metrics["false_positive_rate"] = fp / (fp + tn)

        # ROC curve
        fpr, tpr, _ = roc_curve(self.y_test, y_pred_proba)
        self.metrics["roc_curve"] = (fpr, tpr)

        print("\n📊 Model Evaluation Metrics:")
        print(f"  Accuracy: {self.metrics['accuracy']:.4f}")
        print(f"  AUC-ROC: {self.metrics['auc_roc']:.4f}")
        print(f"  Precision: {self.metrics['precision']:.4f}")
        print(f"  F1 Score: {self.metrics['f1']:.4f}")
        print(f"  TPR: {self.metrics['true_positive_rate']:.4f}")
        print(f"  FPR: {self.metrics['false_positive_rate']:.4f}")

        return self.metrics

    def predict(self, X):
        """
        Predict booking probability for listings.

        Args:
            X: Feature matrix

        Returns:
            Booking probabilities
        """
        return self.model.predict_proba(X)[:, 1]

    def get_feature_importance(self, top_n=20):
        """
        Get top N most important features.

        Args:
            top_n: Number of top features to return

        Returns:
            DataFrame with feature importances
        """
        importances = self.model.feature_importances_
        feature_names = self.X_train.columns.tolist()

        importance_df = pd.DataFrame({
            "feature": feature_names,
            "importance": importances
        }).sort_values("importance", ascending=False)

        return importance_df.head(top_n)

    def save(self, path=None):
        """Save model to disk."""
        if path is None:
            path = os.path.join(MODEL_DIR, "listing_ranker.pkl")

        with open(path, "wb") as f:
            pickle.dump(self, f)

        print(f"✓ Model saved to {path}")

    @staticmethod
    def load(path=None):
        """Load model from disk."""
        if path is None:
            path = os.path.join(MODEL_DIR, "listing_ranker.pkl")

        with open(path, "rb") as f:
            model = pickle.load(f)

        print(f"✓ Model loaded from {path}")
        return model


def rank_listings(ranker, df_listings, guest_features, guest_id):
    """
    Rank listings for a specific guest.

    Args:
        ranker: Trained ListingRanker model
        df_listings: Listings dataframe
        guest_features: Feature engineering object
        guest_id: Guest ID

    Returns:
        DataFrame with ranked listings and probabilities
    """
    # Create feature matrix for all listings with this guest
    X = []
    listing_ids = []

    for _, listing in df_listings.iterrows():
        # Features would be created here
        # This is a simplified version
        listing_ids.append(listing["listing_id"])

    # Get predictions
    probabilities = ranker.predict(pd.DataFrame(X))

    # Create results dataframe
    results = pd.DataFrame({
        "listing_id": listing_ids,
        "booking_probability": probabilities,
        "rank": np.argsort(-probabilities) + 1
    }).sort_values("booking_probability", ascending=False)

    return results
