
# %% [markdown]
# CustomerIQ — Customer Segmentation & Analytics
#
# Jupyter-based exploratory data analysis and customer segmentation.
#
# Dataset: UCI Online Retail Dataset

# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px

from pathlib import Path

from segmentation import (
    load_retail_data,
    prepare_customer_segmentation
)

# %% [markdown]
# ## 1. Load Dataset

# %%
DATA_PATH = Path("../data/Online Retail.xlsx")

if not DATA_PATH.exists():
    DATA_PATH = Path("data/Online Retail.xlsx")

if not DATA_PATH.exists():
    raise FileNotFoundError(
        "Online Retail.xlsx not found. "
        "Place the dataset inside the project's data folder."
    )

df = pd.read_excel(DATA_PATH)

print("Dataset shape:", df.shape)
display(df.head())

# %% [markdown]
# ## 2. Exploratory Data Analysis

# %%
display(df.info())
display(df.describe(include="all"))

print("Missing values:")
display(df.isnull().sum())

# %%
print("Number of unique customers:", df["CustomerID"].nunique())
print("Number of countries:", df["Country"].nunique())
print("Number of invoices:", df["InvoiceNo"].nunique())

# %% [markdown]
# ## 3. Data Cleaning

# %%
cleaned_data = prepare_customer_segmentation(
    df,
    n_clusters=5
)["cleaned_data"]

print("Cleaned dataset shape:", cleaned_data.shape)
display(cleaned_data.head())

# %% [markdown]
# ## 4. Revenue Analysis

# %%
cleaned_data["Month"] = (
    cleaned_data["InvoiceDate"].dt.to_period("M").astype(str)
)

monthly_revenue = (
    cleaned_data.groupby("Month")["TotalAmount"]
    .sum()
    .reset_index()
)

fig = px.line(
    monthly_revenue,
    x="Month",
    y="TotalAmount",
    markers=True,
    title="Monthly Revenue Trend"
)

fig.show()

# %%
country_revenue = (
    cleaned_data.groupby("Country")["TotalAmount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig = px.bar(
    country_revenue,
    x="TotalAmount",
    y="Country",
    orientation="h",
    title="Top 10 Countries by Revenue"
)

fig.show()

# %% [markdown]
# ## 5. RFM Analysis and K-Means Clustering

# %%
results = prepare_customer_segmentation(
    df,
    n_clusters=5
)

rfm = results["rfm"]
segmented = results["segmented"]
cluster_summary = results["cluster_summary"]

print("Silhouette Score:", results["silhouette"])

display(segmented.head())
display(cluster_summary)

# %% [markdown]
# ## 6. Visualise Customer Segments

# %%
fig = px.scatter(
    segmented,
    x="Frequency",
    y="Monetary",
    color="Segment",
    hover_data=["CustomerID", "Recency"],
    title="Customer Segmentation"
)

fig.show()

# %%
fig = px.scatter_3d(
    segmented,
    x="Recency",
    y="Frequency",
    z="Monetary",
    color="Segment",
    hover_data=["CustomerID"],
    title="3D Customer Segmentation"
)

fig.show()

# %% [markdown]
# ## 7. Export Analysis Reports

# %%
OUTPUT_DIR = Path("../outputs")

if not OUTPUT_DIR.exists():
    OUTPUT_DIR = Path("outputs")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

segmented.to_csv(
    OUTPUT_DIR / "customer_segments.csv",
    index=False
)

rfm.to_csv(
    OUTPUT_DIR / "customer_rfm_analysis.csv",
    index=False
)

cluster_summary.to_csv(
    OUTPUT_DIR / "segment_summary.csv",
    index=False
)

print("Reports exported successfully to:", OUTPUT_DIR.resolve())
