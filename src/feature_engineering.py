"""
Feature engineering pipeline for the recommendation model.
Creates features for listings, guests, and their interactions.
"""

import pandas as pd
import numpy as np
from datetime import datetime
from config import AMENITIES, RANDOM_SEED


class FeatureEngineer:
    """Handles feature extraction and transformation."""

    def __init__(self):
        self.scaler = None
        self.feature_columns = []

    def engineer_features(self, df_listings, df_guests, df_interactions):
        """
        Create training dataset with engineered features.

        Args:
            df_listings: Listings dataframe
            df_guests: Guest profiles dataframe
            df_interactions: Interaction dataframe

        Returns:
            X: Feature matrix
            y: Target variable (booked)
        """
        # Merge all data
        df = df_interactions.copy()
        df = df.merge(df_listings, on="listing_id", how="left", suffixes=("", "_listing"))
        df = df.merge(df_guests, on="guest_id", how="left", suffixes=("", "_guest"))

        # Listing features
        listing_features = self._create_listing_features(df)

        # Guest features
        guest_features = self._create_guest_features(df)

        # Interaction features
        interaction_features = self._create_interaction_features(df)

        # Compatibility features
        compatibility_features = self._create_compatibility_features(df)

        # Combine all features
        X = pd.concat(
            [listing_features, guest_features, interaction_features, compatibility_features],
            axis=1
        )

        # Target variable
        y = df["booked"].values

        self.feature_columns = X.columns.tolist()

        return X, y, df

    def _create_listing_features(self, df):
        """Extract listing-specific features."""
        features = pd.DataFrame()

        # Price-related features
        features["price_per_night"] = df["price_per_night"]
        features["price_log"] = np.log1p(df["price_per_night"])
        features["price_percentile"] = df["price_per_night"].rank(pct=True)

        # Listing quality features
        features["superhost"] = df["superhost"].astype(int)
        features["review_score_rating"] = df["review_score_rating"].fillna(4.0)
        features["review_score_log"] = np.log1p(df["number_of_reviews"].fillna(0))
        features["reviews_per_month"] = df["reviews_per_month"].fillna(0)

        # Booking features
        features["instant_bookable"] = df["instant_bookable"].astype(int)
        features["cancellation_policy_flexible"] = (df["cancellation_policy"] == "flexible").astype(int)
        features["cancellation_policy_moderate"] = (df["cancellation_policy"] == "moderate").astype(int)

        # Capacity features
        features["accommodates"] = df["accommodates"]
        features["bedrooms"] = df["bedrooms"]
        features["bathrooms"] = df["bathrooms"]
        features["listing_type_entire_home"] = (df["listing_type"] == "Entire home").astype(int)
        features["listing_type_private_room"] = (df["listing_type"] == "Private room").astype(int)

        # Property features
        features["has_photo"] = df["has_photo"].astype(int)
        features["min_nights"] = df["min_nights"]

        # Amenities (aggregate)
        amenity_cols = [col for col in df.columns if col.startswith("has_")]
        features["amenity_count"] = df[amenity_cols].sum(axis=1)

        for amenity in ["wifi", "kitchen", "parking", "pool"]:
            col_name = f"has_{amenity}"
            if col_name in df.columns:
                features[f"has_{amenity}"] = df[col_name].astype(int)

        # Location feature
        for city in df["city"].unique():
            features[f"city_{city.lower().replace(' ', '_')}"] = (df["city"] == city).astype(int)

        return features

    def _create_guest_features(self, df):
        """Extract guest-specific features."""
        features = pd.DataFrame()

        features["tenure_months"] = df["tenure_months"].fillna(0)
        features["total_bookings"] = df["total_bookings"].fillna(0)
        features["avg_booking_value"] = df["avg_booking_value"].fillna(0)
        features["booking_value_log"] = np.log1p(df["avg_booking_value"].fillna(0))
        features["review_left_rate"] = df["review_left_rate"].fillna(0.5)
        features["cancellation_rate"] = df["cancellation_rate"].fillna(0.05)

        # Guest type
        features["trip_type_leisure"] = (df["trip_type"] == "leisure").astype(int)
        features["trip_type_business"] = (df["trip_type"] == "business").astype(int)

        # Guest trip characteristics
        features["typical_trip_length_days"] = df["typical_trip_length_days"].fillna(3)

        # Price sensitivity
        features["price_sensitive_budget"] = (df["price_sensitivity"] == "budget").astype(int)
        features["price_sensitive_luxury"] = (df["price_sensitivity"] == "luxury").astype(int)

        return features

    def _create_interaction_features(self, df):
        """Extract interaction-specific features."""
        features = pd.DataFrame()

        features["search_rank"] = df["search_rank"]
        features["search_rank_log"] = np.log1p(df["search_rank"])
        features["position_decay"] = np.exp(-0.5 * df["search_rank"])

        return features

    def _create_compatibility_features(self, df):
        """Create features based on guest-listing compatibility."""
        features = pd.DataFrame()

        # Room type match
        features["room_type_match"] = (df["preferred_room_type"] == df["listing_type"]).astype(int)

        # City match
        features["city_match"] = (df["preferred_city"] == df["city"]).astype(int)

        # Price compatibility
        features["price_budget_match"] = (
            (df["price_sensitivity"] == "budget") & (df["price_per_night"] < 100)
        ).astype(int)
        features["price_luxury_match"] = (
            (df["price_sensitivity"] == "luxury") & (df["price_per_night"] > 200)
        ).astype(int)

        # Capacity match
        features["capacity_fit"] = (
            (df["accommodates"] >= 2) & (df["accommodates"] <= 8)
        ).astype(int)

        # Quality preference match
        features["high_rating_preference"] = (df["review_score_rating"] >= 4.6).astype(int)

        return features

    def get_feature_importance_df(self, importances):
        """Create a dataframe of feature importances."""
        if len(importances) != len(self.feature_columns):
            raise ValueError(
                f"Importances length ({len(importances)}) "
                f"doesn't match features ({len(self.feature_columns)})"
            )

        return pd.DataFrame({
            "feature": self.feature_columns,
            "importance": importances
        }).sort_values("importance", ascending=False)
