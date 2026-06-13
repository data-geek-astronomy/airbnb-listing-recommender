"""
Streamlit app for Airbnb Listing Recommendation Engine
Interactive showcase of ML-based personalized recommendations
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import os
import sys

# Add src to path
sys.path.insert(0, os.path.dirname(__file__))

from src.data_generator import generate_listings, generate_guest_profiles, generate_interactions, load_data
from src.feature_engineering import FeatureEngineer
from src.model import ListingRanker
from src.ab_testing import ABTestSimulator, ABTestAnalyzer
from config import DATA_DIR, MODEL_DIR

# Page configuration
st.set_page_config(
    page_title="Airbnb Listing Recommender",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main { padding: 0rem 1rem; }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
    }
    .success-box { background: #d4edda; padding: 10px; border-radius: 5px; }
    .warning-box { background: #fff3cd; padding: 10px; border-radius: 5px; }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_or_generate_data():
    """Load existing data or generate new data."""
    listings_path = os.path.join(DATA_DIR, "listings.csv")

    if os.path.exists(listings_path):
        df_listings, df_guests, df_interactions = load_data()
        st.session_state.data_loaded = True
    else:
        st.info("🔄 Generating synthetic data... This may take a moment.")
        df_listings = generate_listings()
        df_guests = generate_guest_profiles()
        df_interactions = generate_interactions(df_listings, df_guests)
        st.session_state.data_loaded = True

    return df_listings, df_guests, df_interactions


@st.cache_resource
def train_model(df_listings, df_guests, df_interactions):
    """Train the recommendation model."""
    fe = FeatureEngineer()
    X, y, df_merged = fe.engineer_features(df_listings, df_guests, df_interactions)

    ranker = ListingRanker()
    ranker.train(X, y)
    metrics = ranker.evaluate()

    return ranker, fe, X, y, df_merged, metrics


def main():
    """Main Streamlit app."""
    st.title("🏠 Airbnb Listing Recommendation Engine")
    st.markdown("### ML-Powered Personalized Recommendations")

    # Sidebar navigation
    with st.sidebar:
        st.header("Navigation")
        page = st.radio(
            "Select a page:",
            ["Overview", "Data Exploration", "Model Performance", "Live Recommendations", "A/B Testing", "Business Impact"]
        )

    # Load data
    df_listings, df_guests, df_interactions = load_or_generate_data()

    if page == "Overview":
        show_overview(df_listings, df_guests, df_interactions)
    elif page == "Data Exploration":
        show_data_exploration(df_listings, df_guests, df_interactions)
    elif page == "Model Performance":
        show_model_performance(df_listings, df_guests, df_interactions)
    elif page == "Live Recommendations":
        show_live_recommendations(df_listings, df_guests, df_interactions)
    elif page == "A/B Testing":
        show_ab_testing()
    elif page == "Business Impact":
        show_business_impact()


def show_overview(df_listings, df_guests, df_interactions):
    """Overview page with key metrics."""
    st.header("Project Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Listings", len(df_listings), "🏘️")

    with col2:
        st.metric("Guest Profiles", len(df_guests), "👥")

    with col3:
        st.metric("Interactions", len(df_interactions), "📊")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Problem Statement")
        st.info("""
        **Challenge:** Airbnb hosts millions of listings but guests manually search through thousands, leading to:
        - High abandonment rates
        - Low conversion rates
        - Suboptimal guest-listing matches

        **Solution:** Build an ML-powered ranking system that:
        - Learns guest preferences from booking history
        - Predicts listing appeal for each guest
        - Personalizes search results in real-time
        """)

    with col2:
        st.subheader("Approach")
        st.success("""
        ✅ **Data Pipeline**
        - Synthetic data generation mimicking real patterns
        - Feature engineering from booking behavior

        ✅ **Machine Learning**
        - XGBoost classifier for ranking
        - Real-time inference on guest-listing pairs

        ✅ **Experimentation**
        - A/B test framework with statistical rigor
        - Expected 20% improvement in conversion
        """)

    st.divider()

    st.subheader("Key Metrics Summary")
    metrics_col1, metrics_col2, metrics_col3, metrics_col4 = st.columns(4)

    booking_rate = df_interactions["booked"].mean()
    avg_price = df_listings["price_per_night"].mean()
    superhost_pct = df_listings["superhost"].mean()
    avg_reviews = df_listings["review_score_rating"].mean()

    with metrics_col1:
        st.metric("Booking Rate", f"{booking_rate:.1%}")

    with metrics_col2:
        st.metric("Avg Price/Night", f"${avg_price:.0f}")

    with metrics_col3:
        st.metric("Superhost %", f"{superhost_pct:.1%}")

    with metrics_col4:
        st.metric("Avg Rating", f"{avg_reviews:.2f}/5.0")


def show_data_exploration(df_listings, df_guests, df_interactions):
    """Data exploration page."""
    st.header("📊 Data Exploration")

    tab1, tab2, tab3, tab4 = st.tabs(["Listings", "Guests", "Interactions", "Correlations"])

    with tab1:
        st.subheader("Listings Dataset")
        st.dataframe(df_listings.head(10), use_container_width=True)

        col1, col2, col3 = st.columns(3)

        with col1:
            fig, ax = plt.subplots()
            df_listings["price_per_night"].hist(bins=50, ax=ax, edgecolor="black")
            ax.set_xlabel("Price per Night ($)")
            ax.set_ylabel("Count")
            ax.set_title("Price Distribution")
            st.pyplot(fig)

        with col2:
            fig, ax = plt.subplots()
            df_listings["listing_type"].value_counts().plot(kind="bar", ax=ax)
            ax.set_title("Listing Types")
            ax.set_ylabel("Count")
            st.pyplot(fig)

        with col3:
            fig, ax = plt.subplots()
            df_listings["review_score_rating"].hist(bins=30, ax=ax, edgecolor="black")
            ax.set_xlabel("Review Score")
            ax.set_ylabel("Count")
            ax.set_title("Rating Distribution")
            st.pyplot(fig)

    with tab2:
        st.subheader("Guest Profiles Dataset")
        st.dataframe(df_guests.head(10), use_container_width=True)

        col1, col2 = st.columns(2)

        with col1:
            fig, ax = plt.subplots()
            df_guests["total_bookings"].hist(bins=30, ax=ax, edgecolor="black")
            ax.set_xlabel("Total Bookings")
            ax.set_ylabel("Count")
            ax.set_title("Guest Booking History")
            st.pyplot(fig)

        with col2:
            fig, ax = plt.subplots()
            df_guests["trip_type"].value_counts().plot(kind="pie", autopct="%1.1f%%", ax=ax)
            ax.set_title("Trip Types")
            ax.set_ylabel("")
            st.pyplot(fig)

    with tab3:
        st.subheader("Interactions Dataset")
        st.dataframe(df_interactions.head(10), use_container_width=True)

        col1, col2 = st.columns(2)

        with col1:
            booking_by_rank = df_interactions.groupby("search_rank")["booked"].agg(["sum", "count"])
            booking_by_rank["rate"] = booking_by_rank["sum"] / booking_by_rank["count"]

            fig, ax = plt.subplots()
            ax.plot(booking_by_rank.index, booking_by_rank["rate"] * 100, marker="o")
            ax.set_xlabel("Search Rank Position")
            ax.set_ylabel("Booking Rate (%)")
            ax.set_title("Position Effect on Conversions")
            st.pyplot(fig)

        with col2:
            st.metric("Total Bookings", df_interactions["booked"].sum())
            st.metric("Booking Rate", f"{df_interactions['booked'].mean():.2%}")

    with tab4:
        st.subheader("Feature Correlations")
        # Sample data for correlation
        sample_cols = ["price_per_night", "review_score_rating", "number_of_reviews",
                       "superhost", "instant_bookable", "accommodates", "reviews_per_month"]

        if all(col in df_listings.columns for col in sample_cols):
            corr_matrix = df_listings[sample_cols].corr()

            fig, ax = plt.subplots(figsize=(10, 8))
            sns.heatmap(corr_matrix, annot=True, fmt=".2f", cmap="coolwarm", ax=ax, cbar_kws={"shrink": 0.8})
            ax.set_title("Feature Correlation Matrix")
            st.pyplot(fig)


def show_model_performance(df_listings, df_guests, df_interactions):
    """Model performance page."""
    st.header("🤖 Model Performance")

    with st.spinner("Training model..."):
        ranker, fe, X, y, df_merged, metrics = train_model(df_listings, df_guests, df_interactions)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Accuracy", f"{metrics['accuracy']:.4f}")

    with col2:
        st.metric("AUC-ROC", f"{metrics['auc_roc']:.4f}")

    with col3:
        st.metric("Precision", f"{metrics['precision']:.4f}")

    with col4:
        st.metric("F1 Score", f"{metrics['f1']:.4f}")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("ROC Curve")
        fpr, tpr = metrics["roc_curve"]
        fig, ax = plt.subplots()
        ax.plot(fpr, tpr, label=f"AUC = {metrics['auc_roc']:.3f}", linewidth=2)
        ax.plot([0, 1], [0, 1], "k--", label="Random")
        ax.set_xlabel("False Positive Rate")
        ax.set_ylabel("True Positive Rate")
        ax.legend()
        st.pyplot(fig)

    with col2:
        st.subheader("Feature Importance (Top 15)")
        importance_df = ranker.get_feature_importance(top_n=15)

        fig, ax = plt.subplots()
        ax.barh(importance_df["feature"], importance_df["importance"])
        ax.set_xlabel("Importance Score")
        ax.set_title("Top Features for Ranking")
        st.pyplot(fig)

    st.divider()

    st.subheader("Model Insights")

    col1, col2 = st.columns(2)

    with col1:
        st.info(f"""
        **Model Architecture:**
        - Algorithm: XGBoost Classifier
        - Max Depth: 6
        - Learning Rate: 0.1
        - Estimators: 100

        **Data Split:**
        - Training: 80% ({len(X) * 0.8:.0f} samples)
        - Testing: 20% ({len(X) * 0.2:.0f} samples)
        """)

    with col2:
        st.success(f"""
        **Key Findings:**
        - True Positive Rate: {metrics['true_positive_rate']:.2%}
        - False Positive Rate: {metrics['false_positive_rate']:.2%}

        **Implication:** The model correctly identifies bookable listings
        {metrics['true_positive_rate']:.0%} of the time with low false alarms.
        """)


def show_live_recommendations(df_listings, df_guests, df_interactions):
    """Live recommendation demonstration."""
    st.header("🎯 Live Recommendations")

    with st.spinner("Training model..."):
        ranker, fe, X, y, df_merged, metrics = train_model(df_listings, df_guests, df_interactions)

    st.subheader("Select a Guest for Personalized Recommendations")

    guest_id = st.selectbox(
        "Choose Guest ID:",
        df_guests["guest_id"].unique()
    )

    selected_guest = df_guests[df_guests["guest_id"] == guest_id].iloc[0]

    # Display guest profile
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Bookings", int(selected_guest["total_bookings"]))

    with col2:
        st.metric("Avg Booking Value", f"${selected_guest['avg_booking_value']:.0f}")

    with col3:
        st.metric("Tenure (months)", f"{selected_guest['tenure_months']:.0f}")

    st.divider()

    # Sample listings and generate recommendations
    sample_listings = df_listings.sample(min(20, len(df_listings)))

    st.subheader("Top Personalized Recommendations")

    recommendations = []

    for _, listing in sample_listings.iterrows():
        # Simplified feature creation for demo
        price_compatibility = 1 if (
            (selected_guest["price_sensitivity"] == "budget" and listing["price_per_night"] < 100) or
            (selected_guest["price_sensitivity"] == "luxury" and listing["price_per_night"] > 200) or
            selected_guest["price_sensitivity"] == "moderate"
        ) else 0.5

        city_match = 1 if listing["city"] == selected_guest["preferred_city"] else 0.5
        room_match = 1 if listing["listing_type"] == selected_guest["preferred_room_type"] else 0.8

        booking_prob = 0.3 + (0.2 * price_compatibility) + (0.2 * city_match) + (0.2 * room_match) + (0.15 * listing["superhost"])

        recommendations.append({
            "listing_id": listing["listing_id"],
            "name": listing["name"],
            "city": listing["city"],
            "price": f"${listing['price_per_night']:.0f}",
            "type": listing["listing_type"],
            "rating": f"{listing['review_score_rating']:.2f}",
            "superhost": "✓" if listing["superhost"] else "—",
            "booking_prob": f"{booking_prob:.1%}"
        })

    rec_df = pd.DataFrame(recommendations).sort_values("booking_prob", ascending=False).head(10)
    st.dataframe(rec_df, use_container_width=True, hide_index=True)

    st.success(f"✅ Showing top 10 personalized recommendations for Guest {guest_id}")


def show_ab_testing():
    """A/B testing analysis page."""
    st.header("📈 A/B Testing Framework")

    st.subheader("Simulating A/B Test: Rule-Based vs ML-Based Ranking")

    col1, col2, col3 = st.columns(3)

    with col1:
        num_samples = st.number_input("Samples per arm:", value=10000, min_value=1000, step=1000)

    with col2:
        baseline_rate = st.slider("Baseline CTR:", 0.05, 0.30, 0.15, 0.01)

    with col3:
        improvement = st.slider("Expected Improvement:", 0.05, 0.50, 0.20, 0.01)

    st.divider()

    # Run simulation
    simulator = ABTestSimulator()
    baseline, variant = simulator.simulate_test(
        num_samples=int(num_samples),
        baseline_rate=baseline_rate,
        improvement_pct=improvement
    )

    test_stats = simulator.two_proportion_ztest()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Baseline CTR", f"{baseline['conversion_rate']:.2%}")

    with col2:
        st.metric("ML Ranking CTR", f"{variant['conversion_rate']:.2%}")

    with col3:
        improvement_abs = variant['conversion_rate'] - baseline['conversion_rate']
        st.metric("Absolute Lift", f"{improvement_abs:.2%}")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Statistical Test Results")
        significance_color = "green" if test_stats['significant_at_0_05'] else "orange"

        st.markdown(f"""
        **Z-Statistic:** {test_stats['z_statistic']:.4f}

        **P-Value:** {test_stats['p_value']:.6f}

        **Significant at α=0.05:** <span style="color:{significance_color}">{'✓ YES' if test_stats['significant_at_0_05'] else '✗ NO'}</span>

        **95% CI:** [{test_stats['ci_lower']:.2%}, {test_stats['ci_upper']:.2%}]
        """, unsafe_allow_html=True)

    with col2:
        st.subheader("Test Design")
        req_samples = simulator.calculate_sample_size()
        duration = simulator.estimate_duration()

        st.info(f"""
        **Required Sample Size:** {req_samples:,} per arm

        **Total Samples:** {req_samples * 2:,}

        **Est. Duration (at 500 bookings/day):** {duration:.1f} days
        """)

    st.divider()

    st.subheader("Conversion Rates by Arm")

    col1, col2 = st.columns(2)

    with col1:
        fig, ax = plt.subplots()
        arms = ["Rule-Based\n(Baseline)", "ML-Based\n(Variant)"]
        rates = [baseline['conversion_rate'] * 100, variant['conversion_rate'] * 100]
        colors = ["#FF6B6B", "#4ECDC4"]

        bars = ax.bar(arms, rates, color=colors, alpha=0.8, edgecolor="black", linewidth=2)

        for bar, rate in zip(bars, rates):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2., height,
                   f'{rate:.1f}%', ha='center', va='bottom', fontsize=12, fontweight='bold')

        ax.set_ylabel("Conversion Rate (%)", fontsize=11)
        ax.set_ylim(0, max(rates) * 1.15)
        st.pyplot(fig)

    with col2:
        results_df, summary = simulator.create_results_dataframe()
        st.dataframe(results_df, use_container_width=True, hide_index=True)


def show_business_impact():
    """Business impact and ROI analysis."""
    st.header("💰 Business Impact Analysis")

    st.subheader("ROI Projections for ML Ranking Implementation")

    col1, col2, col3 = st.columns(3)

    with col1:
        monthly_bookings = st.number_input("Monthly Bookings:", value=50000, min_value=1000, step=1000)

    with col2:
        avg_booking_value = st.number_input("Avg Booking Value ($):", value=250, min_value=50, step=10)

    with col3:
        improvement_pct = st.slider("Expected Improvement %:", 0.05, 0.50, 0.20)

    implementation_cost = st.slider(
        "One-time Implementation Cost ($):",
        value=100000,
        min_value=10000,
        max_value=500000,
        step=10000
    )

    st.divider()

    # Calculate ROI
    analyzer = ABTestAnalyzer()
    roi = analyzer.calculate_roi(
        num_bookings=monthly_bookings,
        avg_booking_value=avg_booking_value,
        improvement_pct=improvement_pct,
        ml_implementation_cost=implementation_cost
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Monthly Incremental Bookings",
            f"{roi['monthly_incremental_bookings']:.0f}"
        )

    with col2:
        st.metric(
            "Monthly Incremental Revenue",
            f"${roi['monthly_incremental_revenue']:,.0f}"
        )

    with col3:
        st.metric(
            "Annual Incremental Revenue",
            f"${roi['annual_incremental_revenue']:,.0f}"
        )

    with col4:
        st.metric(
            "Payback Period",
            f"{roi['payback_months']:.1f} months"
        )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("5-Year Projection")

        years = []
        cumulative_revenue = []
        cumulative_profit = []

        for year in range(1, 6):
            annual_revenue = roi['annual_incremental_revenue'] * year
            cumulative_revenue.append(annual_revenue)

            if year == 1:
                profit = annual_revenue - implementation_cost
            else:
                profit = annual_revenue

            cumulative_profit.append(profit + sum(cumulative_profit))
            years.append(year)

        fig, ax = plt.subplots()
        ax.plot(years, cumulative_profit, marker="o", linewidth=2, markersize=8, label="Cumulative Profit")
        ax.axhline(0, color="red", linestyle="--", alpha=0.5, label="Break-even")
        ax.fill_between(years, 0, cumulative_profit, alpha=0.3)
        ax.set_xlabel("Year")
        ax.set_ylabel("Cumulative Profit ($)")
        ax.set_title("5-Year ROI Projection")
        ax.legend()
        st.pyplot(fig)

    with col2:
        st.subheader("Key Insights")
        st.success(f"""
        ✅ **Payback Period:** {roi['payback_months']:.1f} months

        ✅ **Year 1 ROI:** {(roi['annual_incremental_revenue'] - implementation_cost) / implementation_cost * 100:.0f}%

        ✅ **5-Year Revenue:** ${roi['annual_incremental_revenue'] * 5:,.0f}

        ✅ **5-Year Profit:** ${roi['annual_incremental_revenue'] * 5 - implementation_cost:,.0f}

        **Recommendation:** Implement ML-based ranking.
        Strong ROI justifies the investment.
        """)

    st.divider()

    st.subheader("Key Metrics for Monitoring")

    metrics_monitoring = {
        "Metric": [
            "Booking Conversion Rate",
            "Click-through Rate",
            "Avg Revenue per Search",
            "Guest Satisfaction",
            "Model Latency",
        ],
        "Baseline Target": [
            f"{baseline_rate := 0.15:.1%}",
            f"{baseline_ctr := 0.20:.1%}",
            f"${baseline_arps := 50:.2f}",
            "4.5/5.0",
            "<100ms",
        ],
        "Expected with ML": [
            f"{baseline_rate * 1.20:.1%}",
            f"{baseline_ctr * 1.25:.1%}",
            f"${baseline_arps * 1.20:.2f}",
            "4.7/5.0",
            "<150ms",
        ],
    }

    metrics_df = pd.DataFrame(metrics_monitoring)
    st.dataframe(metrics_df, use_container_width=True, hide_index=True)


if __name__ == "__main__":
    main()
