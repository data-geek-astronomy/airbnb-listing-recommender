# Configuration for the Listing Recommendation Engine

import os

# Project paths
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
MODEL_DIR = os.path.join(PROJECT_ROOT, "models")
RESULTS_DIR = os.path.join(PROJECT_ROOT, "results")

# Ensure directories exist
for dir_path in [DATA_DIR, MODEL_DIR, RESULTS_DIR]:
    os.makedirs(dir_path, exist_ok=True)

# Data generation parameters
NUM_LISTINGS = 1000
NUM_GUESTS = 500
NUM_INTERACTIONS = 5000

# Listing features
LISTING_CITIES = ["San Francisco", "New York", "Los Angeles", "Miami", "Austin", "Seattle", "Denver"]
LISTING_TYPES = ["Entire home", "Private room", "Shared room"]
AMENITIES = [
    "wifi", "kitchen", "washer", "dryer", "ac", "heating", "hot_tub",
    "pool", "gym", "parking", "tv", "workspace", "ev_charger"
]

# Model parameters
RANDOM_SEED = 42
TEST_SIZE = 0.2
MODEL_TYPE = "xgboost"

# XGBoost hyperparameters
XGB_PARAMS = {
    "max_depth": 6,
    "learning_rate": 0.1,
    "n_estimators": 100,
    "subsample": 0.8,
    "colsample_bytree": 0.8,
    "random_state": RANDOM_SEED
}

# A/B Testing
BASELINE_CLICK_RATE = 0.15  # Baseline CTR for rule-based recommendations
EXPECTED_IMPROVEMENT = 0.20  # Expected 20% improvement from ML
TEST_DURATION_DAYS = 30
