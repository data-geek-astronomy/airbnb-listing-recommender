"""
Synthetic data generator for Airbnb listings and guest interactions.
Mimics real Airbnb booking patterns and guest preferences.
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import random
from config import *


def generate_listings(n_listings=NUM_LISTINGS):
    """Generate synthetic Airbnb listings."""
    listings = []

    for listing_id in range(1, n_listings + 1):
        listing = {
            "listing_id": listing_id,
            "name": f"Beautiful Place {listing_id}",
            "city": random.choice(LISTING_CITIES),
            "listing_type": random.choice(LISTING_TYPES),
            "price_per_night": np.random.lognormal(4.5, 0.8),  # Log-normal distribution
            "bedrooms": np.random.choice([1, 2, 3, 4, 5], p=[0.3, 0.35, 0.2, 0.1, 0.05]),
            "bathrooms": np.random.choice([1, 1.5, 2, 2.5, 3], p=[0.3, 0.2, 0.3, 0.1, 0.1]),
            "accommodates": np.random.choice([1, 2, 4, 6, 8], p=[0.2, 0.3, 0.3, 0.15, 0.05]),
            "superhost": np.random.choice([0, 1], p=[0.7, 0.3]),
            "review_score_rating": np.random.normal(4.7, 0.3),  # Most listings have high ratings
            "number_of_reviews": int(np.random.exponential(20)),
            "instant_bookable": np.random.choice([0, 1], p=[0.4, 0.6]),
            "cancellation_policy": random.choice(["flexible", "moderate", "strict"]),
            "has_photo": np.random.choice([0, 1], p=[0.05, 0.95]),
            "reviews_per_month": np.random.exponential(2),
            "min_nights": np.random.choice([1, 2, 3, 7, 30], p=[0.4, 0.2, 0.2, 0.1, 0.1]),
        }

        # Add amenities as binary features
        for amenity in AMENITIES:
            listing[f"has_{amenity}"] = np.random.choice([0, 1], p=[0.5, 0.5])

        listings.append(listing)

    df_listings = pd.DataFrame(listings)
    df_listings["price_per_night"] = df_listings["price_per_night"].clip(30, 500)
    df_listings["review_score_rating"] = df_listings["review_score_rating"].clip(3.0, 5.0)

    return df_listings


def generate_guest_profiles(n_guests=NUM_GUESTS):
    """Generate synthetic guest profiles with booking history."""
    guests = []

    for guest_id in range(1, n_guests + 1):
        guest = {
            "guest_id": guest_id,
            "tenure_months": np.random.exponential(12),
            "total_bookings": int(np.random.exponential(5)) + 1,
            "avg_booking_value": np.random.lognormal(4.4, 0.7),
            "preferred_room_type": random.choice(LISTING_TYPES),
            "preferred_city": random.choice(LISTING_CITIES),
            "price_sensitivity": np.random.choice(["budget", "moderate", "luxury"], p=[0.3, 0.5, 0.2]),
            "typical_trip_length_days": np.random.choice([1, 2, 3, 7, 14, 30], p=[0.1, 0.15, 0.15, 0.3, 0.2, 0.1]),
            "trip_type": random.choice(["leisure", "business", "family"]),
            "review_left_rate": np.random.uniform(0.3, 1.0),
            "cancellation_rate": np.random.uniform(0, 0.2),
        }
        guests.append(guest)

    df_guests = pd.DataFrame(guests)
    return df_guests


def generate_interactions(df_listings, df_guests, n_interactions=NUM_INTERACTIONS):
    """
    Generate synthetic booking interactions and clicks.
    Mimics guest search sessions and booking patterns.
    """
    interactions = []

    for _ in range(n_interactions):
        guest = df_guests.sample(1).iloc[0]

        # Generate search session with multiple clicks
        num_clicks = np.random.choice([1, 2, 3, 5], p=[0.3, 0.3, 0.25, 0.15])

        for click_rank in range(num_clicks):
            # Sample listing with bias towards matches with guest preferences
            if np.random.random() < 0.6:  # 60% preference matching
                candidate_listings = df_listings[
                    (df_listings["city"] == guest["preferred_city"]) |
                    (df_listings["listing_type"] == guest["preferred_room_type"])
                ]
                if len(candidate_listings) > 0:
                    listing = candidate_listings.sample(1).iloc[0]
                else:
                    listing = df_listings.sample(1).iloc[0]
            else:
                listing = df_listings.sample(1).iloc[0]

            # Determine if clicked and booked
            clicked = 1
            booked = 0

            # Higher booking probability for superhost, instant bookable, and price match
            base_booking_prob = 0.15
            if listing["superhost"]:
                base_booking_prob += 0.10
            if listing["instant_bookable"]:
                base_booking_prob += 0.05

            # Price sensitivity affects booking
            if guest["price_sensitivity"] == "budget" and listing["price_per_night"] < 100:
                base_booking_prob += 0.15
            elif guest["price_sensitivity"] == "luxury" and listing["price_per_night"] > 200:
                base_booking_prob += 0.15

            # Decaying probability based on position in search results
            position_decay = np.exp(-0.5 * click_rank)
            final_booking_prob = base_booking_prob * position_decay

            if np.random.random() < final_booking_prob:
                booked = 1

            interaction = {
                "guest_id": guest["guest_id"],
                "listing_id": listing["listing_id"],
                "session_date": (datetime.now() - timedelta(days=np.random.randint(1, 180))).date(),
                "search_rank": click_rank + 1,
                "clicked": clicked,
                "booked": booked,
                "booking_value": listing["price_per_night"] * guest["typical_trip_length_days"] if booked else 0,
                "days_stayed": guest["typical_trip_length_days"] if booked else 0,
            }
            interactions.append(interaction)

    df_interactions = pd.DataFrame(interactions)
    return df_interactions


def save_data(df_listings, df_guests, df_interactions):
    """Save generated data to CSV files."""
    df_listings.to_csv(os.path.join(DATA_DIR, "listings.csv"), index=False)
    df_guests.to_csv(os.path.join(DATA_DIR, "guest_profiles.csv"), index=False)
    df_interactions.to_csv(os.path.join(DATA_DIR, "interactions.csv"), index=False)

    print(f"✓ Saved {len(df_listings)} listings to data/listings.csv")
    print(f"✓ Saved {len(df_guests)} guest profiles to data/guest_profiles.csv")
    print(f"✓ Saved {len(df_interactions)} interactions to data/interactions.csv")


def load_data():
    """Load data from CSV files."""
    df_listings = pd.read_csv(os.path.join(DATA_DIR, "listings.csv"))
    df_guests = pd.read_csv(os.path.join(DATA_DIR, "guest_profiles.csv"))
    df_interactions = pd.read_csv(os.path.join(DATA_DIR, "interactions.csv"))

    return df_listings, df_guests, df_interactions


if __name__ == "__main__":
    print("Generating synthetic Airbnb data...")
    df_listings = generate_listings()
    df_guests = generate_guest_profiles()
    df_interactions = generate_interactions(df_listings, df_guests)

    print("\n📊 Data Generation Summary:")
    print(f"  Listings: {len(df_listings)}")
    print(f"  Guests: {len(df_guests)}")
    print(f"  Interactions: {len(df_interactions)}")
    print(f"  Bookings: {df_interactions['booked'].sum()}")
    print(f"  Booking Rate: {df_interactions['booked'].mean():.2%}")

    save_data(df_listings, df_guests, df_interactions)
