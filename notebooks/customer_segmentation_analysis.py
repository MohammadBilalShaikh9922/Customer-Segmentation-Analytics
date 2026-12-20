
# %% [markdown]
# # Customer Segmentation & Analytics
# ## RFM Analysis and K-Means Clustering

# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

from segmentation import (
    clean_retail_data,
    calculate_rfm,
    perform_segmentation
)

# %% [markdown]
# ## 1. Load Dataset

# %%
DATA_PATH = Path("../data/Online Retail.xlsx")

if not DATA_PATH.exists():
    DATA_PATH = Path("data/Online Retail.xlsx")

if not DATA_PATH.exists():
    raise FileNotFoundError(
        "Place Online Retail.xlsx inside the project's data folder."
    )

df = pd.read_excel(DATA_PATH)

print("Dataset shape:", df.shape)
display(df.head())

# %% [markdown]
# ## 2. Explore Dataset

# %%
print("Dataset information:")
df.info()

print("\nMissing values:")
display(df.isnull().sum().to_frame("Missing Values"))

print("\nDuplicate records:", df.duplicated().sum())

# %%
display(df.describe(include="all").T)

# %% [markdown]
# ## 3. Clean Dataset

# %%
cleaned = clean_retail_data(df)

print("Original records:", len(df))
print("Cleaned records:", len(cleaned))
print("Records removed:", len(df) - len(cleaned))

display(cleaned.head())

# %% [markdown]
# ## 4. Exploratory Data Analysis

# %%
plt.figure(figsize=(10, 5))
sns.histplot(cleaned["TotalAmount"], bins=50)
plt.title("Transaction Amount Distribution")
plt.xlabel("Transaction Amount")
plt.show()

# %%
country_revenue = (
    cleaned.groupby("Country")["TotalAmount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 6))
country_revenue.sort_values().plot(kind="barh")
plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue")
plt.show()

# %%
monthly = cleaned.copy()

monthly["Month"] = (
    monthly["InvoiceDate"].dt.to_period("M").astype(str)
)

monthly_revenue = (
    monthly.groupby("Month")["TotalAmount"].sum()
)

plt.figure(figsize=(12, 5))
monthly_revenue.plot(marker="o")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# %% [markdown]
# ## 5. Calculate RFM Metrics

# %%
rfm = calculate_rfm(cleaned)

display(rfm.head())

print("Number of unique customers:", len(rfm))

# %%
rfm[["Recency", "Frequency", "Monetary"]].hist(
    figsize=(12, 8),
    bins=30
)

plt.suptitle("RFM Feature Distributions")
plt.tight_layout()
plt.show()

# %% [markdown]
# ## 6. Find a Suitable Number of Clusters

# %%
features = np.log1p(
    rfm[["Recency", "Frequency", "Monetary"]]
)

scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)

inertia_values = []
silhouette_values = []

max_clusters = min(8, len(rfm) - 1)

for k in range(2, max_clusters + 1):

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(scaled_features)

    inertia_values.append(model.inertia_)

    silhouette_values.append(
        silhouette_score(scaled_features, labels)
    )

# %%
cluster_values = list(range(2, max_clusters + 1))

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

axes[0].plot(
    cluster_values,
    inertia_values,
    marker="o"
)

axes[0].set_title("Elbow Method")
axes[0].set_xlabel("Number of Clusters")
axes[0].set_ylabel("Inertia")

axes[1].plot(
    cluster_values,
    silhouette_values,
    marker="o"
)

axes[1].set_title("Silhouette Score")
axes[1].set_xlabel("Number of Clusters")
axes[1].set_ylabel("Silhouette Score")

plt.tight_layout()
plt.show()

# %% [markdown]
# ## 7. Train Final K-Means Model
#
# Select the cluster count after examining the Elbow
# and Silhouette plots. The dashboard default is 5.

# %%
N_CLUSTERS = 5

segmented, cluster_summary, silhouette = (
    perform_segmentation(
        rfm,
        n_clusters=N_CLUSTERS
    )
)

print("Silhouette score:", silhouette)

display(segmented.head())
display(cluster_summary.round(2))

# %% [markdown]
# ## 8. Visualise Customer Segments

# %%
plt.figure(figsize=(12, 7))

sns.scatterplot(
    data=segmented,
    x="Frequency",
    y="Monetary",
    hue="Segment",
    palette="tab10",
    alpha=0.7
)

plt.title("Customer Segmentation")
plt.xlabel("Purchase Frequency")
plt.ylabel("Monetary Value")
plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
plt.tight_layout()
plt.show()

# %% [markdown]
# ## 9. Segment Summary

# %%
segment_summary = (
    segmented.groupby("Segment")
    .agg(
        Customers=("CustomerID", "count"),
        Average_Recency=("Recency", "mean"),
        Average_Frequency=("Frequency", "mean"),
        Average_Monetary=("Monetary", "mean")
    )
    .round(2)
)

display(segment_summary)

# %% [markdown]
# ## 10. Export Results

# %%
output_folder = Path("../outputs")
output_folder.mkdir(exist_ok=True)

segmented.to_csv(
    output_folder / "customer_segmentation_report.csv",
    index=False
)

segment_summary.to_csv(
    output_folder / "customer_segment_summary.csv"
)

rfm.to_csv(
    output_folder / "customer_rfm_analysis.csv",
    index=False
)

print("Reports exported successfully.")
