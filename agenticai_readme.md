# Data Analysis Agents

A lightweight, dependency-minimal toolkit of "agent" classes for automated
exploratory data analysis (EDA) on pandas DataFrames. Each agent handles one
concern — profiling, cleaning, visualization suggestions, or statistical
analysis — so they can be used independently or chained into a pipeline.

## Features

- **`ProfilingAgent`** — Builds a structural profile of a DataFrame: row/column
  counts, dtypes, missing value counts, skewness, and high-level recommendations.
- **`CleaningAdvisorAgent`** — Suggests a per-column imputation strategy
  (mean / median / mode) based on data type and skewness.
- **`CleaningAgent`** — Suggests general cleaning actions and applies
  imputation recommendations to a DataFrame.
- **`EDAAgent`** — Suggests appropriate visualizations (histograms, boxplots,
  count plots, scatter plots) based on a profile.
- **`StatisticalAnalysisAgent`** — Computes summary statistics and pairwise
  correlation analysis with strength/interpretation labels.

## Requirements

- Python 3.8+
- pandas

Install dependencies:

```bash
pip install pandas
```

## Usage

```python
import pandas as pd
from agents import (
    ProfilingAgent,
    CleaningAdvisorAgent,
    CleaningAgent,
    EDAAgent,
    StatisticalAnalysisAgent,
)

df = pd.read_csv("your_data.csv")

# 1. Profile the dataset
profiler = ProfilingAgent()
profile = profiler.get_profile(df)

# 2. Get cleaning recommendations and apply them
advisor = CleaningAdvisorAgent()
recommendations = advisor.generate_recommendations(profile)

cleaner = CleaningAgent()
df_clean = cleaner.apply_recommendations(df, recommendations)

# 3. Get visualization suggestions
eda = EDAAgent()
viz_suggestions = eda.suggest_visualizations(profile)
relationship_suggestions = eda.suggest_relationship_analysis(profile)

# 4. Run statistical analysis
stats_agent = StatisticalAnalysisAgent()
report = stats_agent.analyze(df_clean)

print(report)
```

## Project Structure

```
.
├── agents.py       # All agent classes
├── .gitignore
└── README.md
```

## Notes

- `ProfilingAgent.get_profile()` returns the `profile` dict expected as input
  by `CleaningAdvisorAgent`, `EDAAgent`, and cleaning workflows — run it first.
- Numeric columns are detected via `dtype in ["int64", "float64"]`; if your
  DataFrame uses other numeric dtypes (e.g. `Int32`, `float32`), extend those
  checks accordingly.

## License

Add a license of your choice (e.g. MIT) here.
