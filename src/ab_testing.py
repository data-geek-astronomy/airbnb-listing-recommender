"""
A/B Testing framework for comparing baseline vs ML ranking.
Includes statistical test design, simulation, and result analysis.
"""

import numpy as np
import pandas as pd
from scipy import stats
from datetime import datetime, timedelta
from config import BASELINE_CLICK_RATE, EXPECTED_IMPROVEMENT, TEST_DURATION_DAYS


class ABTestSimulator:
    """Simulates A/B test results for ranking algorithms."""

    def __init__(self):
        self.baseline_results = None
        self.variant_results = None
        self.statistical_power = None

    def simulate_test(self, num_samples=10000, baseline_rate=BASELINE_CLICK_RATE,
                      improvement_pct=EXPECTED_IMPROVEMENT):
        """
        Simulate A/B test between baseline (rule-based) and variant (ML-based) ranking.

        Args:
            num_samples: Number of bookings to simulate
            baseline_rate: Baseline booking conversion rate
            improvement_pct: Expected improvement percentage

        Returns:
            Dictionary with test results
        """
        # Generate baseline results (rule-based ranking)
        baseline_conversions = np.random.binomial(1, baseline_rate, num_samples)

        # Generate variant results (ML ranking) with improvement
        variant_rate = baseline_rate * (1 + improvement_pct)
        variant_conversions = np.random.binomial(1, variant_rate, num_samples)

        self.baseline_results = {
            "conversions": baseline_conversions.sum(),
            "total_samples": num_samples,
            "conversion_rate": baseline_conversions.mean(),
            "std_error": np.sqrt(baseline_rate * (1 - baseline_rate) / num_samples),
        }

        self.variant_results = {
            "conversions": variant_conversions.sum(),
            "total_samples": num_samples,
            "conversion_rate": variant_conversions.mean(),
            "std_error": np.sqrt(variant_rate * (1 - variant_rate) / num_samples),
        }

        return self.baseline_results, self.variant_results

    def two_proportion_ztest(self):
        """
        Perform two-proportion z-test for statistical significance.

        Returns:
            Dictionary with test statistics and p-value
        """
        if self.baseline_results is None or self.variant_results is None:
            raise ValueError("Must run simulate_test first")

        baseline_conv = self.baseline_results["conversions"]
        variant_conv = self.variant_results["conversions"]
        n = self.baseline_results["total_samples"]

        # Pooled proportion
        p_pool = (baseline_conv + variant_conv) / (2 * n)

        # Standard error
        se = np.sqrt(2 * p_pool * (1 - p_pool) / n)

        # Z-statistic
        z_stat = (self.variant_results["conversion_rate"] - self.baseline_results["conversion_rate"]) / se

        # P-value (two-tailed)
        p_value = 2 * (1 - stats.norm.cdf(abs(z_stat)))

        # Confidence interval
        ci = 1.96 * se

        return {
            "z_statistic": z_stat,
            "p_value": p_value,
            "significant_at_0_05": p_value < 0.05,
            "significant_at_0_01": p_value < 0.01,
            "ci_lower": (self.variant_results["conversion_rate"] - self.baseline_results["conversion_rate"]) - ci,
            "ci_upper": (self.variant_results["conversion_rate"] - self.baseline_results["conversion_rate"]) + ci,
        }

    def calculate_sample_size(self, baseline_rate=BASELINE_CLICK_RATE,
                             improvement_pct=EXPECTED_IMPROVEMENT,
                             alpha=0.05, beta=0.2):
        """
        Calculate required sample size for desired statistical power.

        Args:
            baseline_rate: Baseline conversion rate
            improvement_pct: Expected improvement percentage
            alpha: Type I error rate
            beta: Type II error rate

        Returns:
            Required sample size per arm
        """
        variant_rate = baseline_rate * (1 + improvement_pct)

        # Effect size (Cohen's h)
        p1 = baseline_rate
        p2 = variant_rate
        h = 2 * (np.arcsin(np.sqrt(p2)) - np.arcsin(np.sqrt(p1)))

        # Critical values
        z_alpha = stats.norm.ppf(1 - alpha / 2)
        z_beta = stats.norm.ppf(1 - beta)

        # Sample size formula
        n = ((z_alpha + z_beta) ** 2 * 2) / (h ** 2)

        return int(np.ceil(n))

    def estimate_duration(self, daily_bookings=500):
        """
        Estimate test duration based on daily traffic.

        Args:
            daily_bookings: Number of bookings per day

        Returns:
            Estimated duration in days
        """
        required_n = self.calculate_sample_size()
        total_bookings = required_n * 2  # Two arms

        duration_days = total_bookings / daily_bookings

        return duration_days

    def get_results_summary(self):
        """Generate comprehensive test results summary."""
        if self.baseline_results is None:
            raise ValueError("Must run simulate_test first")

        test_stats = self.two_proportion_ztest()

        summary = {
            "baseline": self.baseline_results,
            "variant": self.variant_results,
            "improvement": {
                "absolute": self.variant_results["conversion_rate"] - self.baseline_results["conversion_rate"],
                "relative": (
                    (self.variant_results["conversion_rate"] - self.baseline_results["conversion_rate"]) /
                    self.baseline_results["conversion_rate"]
                ),
            },
            "statistics": test_stats,
            "sample_size_required": self.calculate_sample_size(),
            "estimated_duration_days": self.estimate_duration(),
        }

        return summary

    def create_results_dataframe(self):
        """Create formatted results dataframe."""
        summary = self.get_results_summary()

        results = pd.DataFrame({
            "Metric": [
                "Conversion Rate",
                "Conversions",
                "Total Samples",
                "Confidence Interval",
            ],
            "Baseline": [
                f"{summary['baseline']['conversion_rate']:.2%}",
                summary['baseline']['conversions'],
                summary['baseline']['total_samples'],
                "—",
            ],
            "Variant (ML)": [
                f"{summary['variant']['conversion_rate']:.2%}",
                summary['variant']['conversions'],
                summary['variant']['total_samples'],
                f"{summary['statistics']['ci_lower']:.2%} to {summary['statistics']['ci_upper']:.2%}",
            ],
        })

        return results, summary


class ABTestAnalyzer:
    """Analyzes A/B test results and provides business insights."""

    @staticmethod
    def calculate_roi(num_bookings, avg_booking_value, improvement_pct,
                      ml_implementation_cost=10000):
        """
        Calculate ROI of ML-based ranking.

        Args:
            num_bookings: Monthly bookings
            avg_booking_value: Average booking revenue
            improvement_pct: Conversion improvement percentage
            ml_implementation_cost: One-time implementation cost

        Returns:
            ROI metrics
        """
        # Monthly incremental revenue
        incremental_bookings = num_bookings * improvement_pct
        monthly_incremental_revenue = incremental_bookings * avg_booking_value

        # Annual metrics
        annual_incremental_revenue = monthly_incremental_revenue * 12
        roi_first_year = (annual_incremental_revenue - ml_implementation_cost) / ml_implementation_cost * 100

        payback_months = ml_implementation_cost / monthly_incremental_revenue

        return {
            "monthly_incremental_bookings": incremental_bookings,
            "monthly_incremental_revenue": monthly_incremental_revenue,
            "annual_incremental_revenue": annual_incremental_revenue,
            "roi_first_year_pct": roi_first_year,
            "payback_months": payback_months,
        }
