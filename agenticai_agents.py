"""
agents.py

A collection of lightweight "agent" classes for automated exploratory data
analysis (EDA), data profiling, cleaning recommendations, and statistical
analysis on pandas DataFrames.

Classes:
    - ProfilingAgent: Generates a structural profile of a DataFrame
      (shape, dtypes, missing values, skewness, recommendations).
    - CleaningAgent: Suggests and applies missing-value cleaning strategies.
    - CleaningAdvisorAgent: Generates column-specific cleaning recommendations
      based on data type and skewness.
    - EDAAgent: Suggests visualizations and relationship analyses based on
      a data profile.
    - StatisticalAnalysisAgent: Computes summary statistics and pairwise
      correlations with interpretations.
"""

import pandas as pd


class StatisticalAnalysisAgent:
    """Computes summary statistics and correlation analysis for a DataFrame."""

    def analyze(self, df):
        report = {
            "correlations": [],
            "summary": {}
        }

        numeric_df = df.select_dtypes(include="number")

        # -------------------------
        # SUMMARY STATISTICS
        # -------------------------
        for col in numeric_df.columns:
            report["summary"][col] = {
                "mean": numeric_df[col].mean(),
                "std": numeric_df[col].std(),
                "min": numeric_df[col].min(),
                "max": numeric_df[col].max()
            }

        # -------------------------
        # CORRELATION ANALYSIS
        # -------------------------
        corr_matrix = numeric_df.corr()

        for i in range(len(corr_matrix.columns)):
            for j in range(i + 1, len(corr_matrix.columns)):
                col1 = corr_matrix.columns[i]
                col2 = corr_matrix.columns[j]
                corr_value = corr_matrix.iloc[i, j]

                if abs(corr_value) >= 0.7:
                    strength = "Strong"
                elif abs(corr_value) >= 0.4:
                    strength = "Moderate"
                else:
                    strength = "Weak"

                report["correlations"].append({
                    "pair": f"{col1} vs {col2}",
                    "correlation": round(corr_value, 2),
                    "strength": strength,
                    "interpretation": self._interpret(corr_value)
                })

        return report

    def _interpret(self, value):
        if value > 0:
            return "Positive relationship"
        elif value < 0:
            return "Negative relationship"
        else:
            return "No linear relationship"


class EDAAgent:
    """Suggests visualizations and relationship analyses based on a data profile."""

    def suggest_visualizations(self, profile):
        suggestions = []
        data_types = profile["data_types"]

        for column, dtype in data_types.items():
            if dtype in ["int64", "float64"]:
                suggestions.append({
                    "column": column,
                    "plot": "Histogram",
                    "reason": "Understand distribution and skewness."
                })
                suggestions.append({
                    "column": column,
                    "plot": "Boxplot",
                    "reason": "Detect outliers."
                })
            else:
                suggestions.append({
                    "column": column,
                    "plot": "Count Plot",
                    "reason": "Understand category frequency."
                })

        return suggestions

    def suggest_relationship_analysis(self, profile):
        suggestions = []
        numeric_columns = []

        for column, dtype in profile["data_types"].items():
            if dtype in ["int64", "float64"]:
                numeric_columns.append(column)

        for i in range(len(numeric_columns)):
            for j in range(i + 1, len(numeric_columns)):
                suggestions.append({
                    "column_1": numeric_columns[i],
                    "column_2": numeric_columns[j],
                    "plot": "Scatter Plot",
                    "analysis": "Correlation",
                    "reason": "Both variables are numeric."
                })

        return suggestions


class CleaningAgent:
    """Suggests and applies missing-value cleaning strategies."""

    def suggest_actions(self, profile):
        total_missing = sum(profile["missing_values"].values())

        if total_missing > 0:
            actions = [
                "Fill numeric columns with mean",
                "Fill numeric columns with median",
                "Drop rows with missing values"
            ]
            return actions

        return ["No cleaning required"]

    def apply_recommendations(self, df, recommendations):
        for rec in recommendations:
            column = rec["column"]
            strategy = rec["strategy"]

            if strategy == "Mean":
                mean_value = df[column].mean()
                df[column] = df[column].fillna(mean_value)
            elif strategy == "Median":
                median_value = df[column].median()
                df[column] = df[column].fillna(median_value)
            elif strategy == "Mode":
                mode_value = df[column].mode()[0]
                df[column] = df[column].fillna(mode_value)

        return df


class ProfilingAgent:
    """Generates a structural profile of a DataFrame."""

    def get_profile(self, df):
        numeric_columns = df.select_dtypes(include="number")
        skewness = numeric_columns.skew().to_dict()
        missing_values = df.isnull().sum().to_dict()

        recommendations = []
        if sum(missing_values.values()) > 0:
            recommendations.append(
                "Missing values detected. Consider cleaning the dataset."
            )

        profile = {
            "rows": df.shape[0],
            "columns": df.shape[1],
            "column_names": list(df.columns),
            "data_types": df.dtypes.astype(str).to_dict(),
            "missing_values": missing_values,
            "recommendations": recommendations,
            "skewness": skewness,
        }

        return profile


class CleaningAdvisorAgent:
    """Generates column-specific cleaning recommendations based on
    data type and skewness."""

    def generate_recommendations(self, profile):
        recommendations = []
        data_types = profile["data_types"]
        missing_values = profile["missing_values"]
        skewness = profile["skewness"]

        for column, missing_count in missing_values.items():
            if missing_count == 0:
                continue

            column_type = data_types[column]

            # Numeric columns
            if column_type in ["int64", "float64"]:
                column_skewness = skewness.get(column, 0)

                if -0.5 <= column_skewness <= 0.5:
                    recommendations.append({
                        "column": column,
                        "strategy": "Mean",
                        "reason": "Distribution is approximately symmetric.",
                        "missing_values": missing_count
                    })
                else:
                    recommendations.append({
                        "column": column,
                        "strategy": "Median",
                        "reason": "Distribution is skewed.",
                        "missing_values": missing_count
                    })
            # Categorical columns
            else:
                recommendations.append({
                    "column": column,
                    "column_type": column_type,
                    "strategy": "Mode",
                    "reason": "Categorical variable.",
                    "missing_values": missing_count
                })

        return recommendations
