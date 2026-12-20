
import pandas as pd
import numpy as np

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


REQUIRED_COLUMNS = [
    "InvoiceNo",
    "StockCode",
    "Description",
    "Quantity",
    "InvoiceDate",
    "UnitPrice",
    "CustomerID",
    "Country",
]


def load_retail_data(file):
    """Load an Online Retail Excel or CSV file."""

    if isinstance(file, str):
        if file.lower().endswith(".csv"):
            df = pd.read_csv(file)
        else:
            df = pd.read_excel(file)
    else:
        filename = getattr(file, "name", "").lower()

        if filename.endswith(".csv"):
            df = pd.read_csv(file)
        else:
            df = pd.read_excel(file)

    return df


def clean_retail_data(df):
    """Clean and prepare retail transaction records."""

    df = df.copy()

    missing = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            "Missing required columns: " + ", ".join(missing)
        )

    df["InvoiceNo"] = df["InvoiceNo"].astype(str)
    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"], errors="coerce"
    )

    df["Quantity"] = pd.to_numeric(
        df["Quantity"], errors="coerce"
    )

    df["UnitPrice"] = pd.to_numeric(
        df["UnitPrice"], errors="coerce"
    )

    df["CustomerID"] = pd.to_numeric(
        df["CustomerID"], errors="coerce"
    )

    df = df.dropna(
        subset=[
            "InvoiceDate",
            "Quantity",
            "UnitPrice",
            "CustomerID",
        ]
    )

    df = df.drop_duplicates()

    # Remove cancelled invoices.
    df = df[
        ~df["InvoiceNo"].str.upper().str.startswith("C")
    ]

    # Keep valid positive sales.
    df = df[
        (df["Quantity"] > 0) &
        (df["UnitPrice"] > 0)
    ]

    df = df[df["CustomerID"] > 0]

    df["CustomerID"] = df["CustomerID"].astype(int)

    df["TotalAmount"] = (
        df["Quantity"] * df["UnitPrice"]
    )

    if df.empty:
        raise ValueError(
            "No valid transaction records remain after cleaning."
        )

    return df.reset_index(drop=True)


def calculate_rfm(df):
    """Calculate Recency, Frequency and Monetary values."""

    reference_date = (
        df["InvoiceDate"].max() + pd.Timedelta(days=1)
    )

    rfm = df.groupby("CustomerID").agg(
        Recency=(
            "InvoiceDate",
            lambda dates: (
                reference_date - dates.max()
            ).days
        ),
        Frequency=("InvoiceNo", "nunique"),
        Monetary=("TotalAmount", "sum"),
    )

    rfm = rfm.reset_index()

    rfm = rfm[
        (rfm["Frequency"] > 0) &
        (rfm["Monetary"] > 0)
    ]

    return rfm.reset_index(drop=True)


def assign_segment_names(cluster_summary):
    """Give clusters meaningful names based on RFM behaviour."""

    ordered = cluster_summary.sort_values(
        "BusinessScore",
        ascending=False
    )

    names = [
        "Champions",
        "Loyal Customers",
        "Potential Loyalists",
        "Promising Customers",
        "Needs Attention",
        "At Risk Customers",
        "Lost / Low Engagement",
        "Other Customers",
    ]

    mapping = {}

    for position, cluster_id in enumerate(ordered.index):
        mapping[cluster_id] = (
            names[position]
            if position < len(names)
            else f"Customer Segment {position + 1}"
        )

    return mapping


def perform_segmentation(rfm, n_clusters=5, random_state=42):
    """Apply K-Means clustering to RFM customer data."""

    if len(rfm) < n_clusters:
        raise ValueError(
            f"At least {n_clusters} customers are needed "
            "for this cluster count."
        )

    result = rfm.copy()

    # Reduce the effect of highly skewed monetary/frequency values.
    features = result[
        ["Recency", "Frequency", "Monetary"]
    ].copy()

    features = np.log1p(features)

    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(features)

    model = KMeans(
        n_clusters=n_clusters,
        random_state=random_state,
        n_init=10
    )

    result["Cluster"] = model.fit_predict(scaled_features)

    cluster_summary = result.groupby("Cluster").agg(
        Recency=("Recency", "mean"),
        Frequency=("Frequency", "mean"),
        Monetary=("Monetary", "mean"),
        CustomerCount=("CustomerID", "count"),
    )

    # Higher frequency and monetary value are desirable.
    # Lower recency is desirable.
    cluster_summary["BusinessScore"] = (
        -cluster_summary["Recency"].rank(pct=True)
        + cluster_summary["Frequency"].rank(pct=True)
        + cluster_summary["Monetary"].rank(pct=True)
    )

    segment_mapping = assign_segment_names(cluster_summary)

    result["Segment"] = result["Cluster"].map(
        segment_mapping
    )

    silhouette = None

    if n_clusters > 1 and len(result) > n_clusters:
        try:
            silhouette = silhouette_score(
                scaled_features,
                result["Cluster"]
            )
        except ValueError:
            silhouette = None

    return result, cluster_summary, silhouette


def prepare_customer_segmentation(df, n_clusters=5):
    """Run the full data cleaning and segmentation pipeline."""

    cleaned = clean_retail_data(df)

    rfm = calculate_rfm(cleaned)

    if len(rfm) < n_clusters:
        raise ValueError(
            "The dataset contains fewer customers than the "
            "selected number of clusters."
        )

    segmented, summary, silhouette = perform_segmentation(
        rfm,
        n_clusters=n_clusters
    )

    return {
        "cleaned_data": cleaned,
        "rfm": rfm,
        "segmented": segmented,
        "cluster_summary": summary,
        "silhouette": silhouette,
    }
