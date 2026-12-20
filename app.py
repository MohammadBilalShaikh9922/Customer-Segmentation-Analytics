
import streamlit as st
import pandas as pd
import plotly.express as px

from segmentation import load_retail_data, prepare_customer_segmentation


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="CustomerIQ | Customer Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# CUSTOM STYLING
# =========================================================

st.markdown("""
<style>
    .stApp {
        background: #080d18;
        color: #e8eefc;
    }

    [data-testid="stSidebar"] {
        background: #101827;
        border-right: 1px solid #263449;
    }

    .hero {
        padding: 30px;
        border-radius: 18px;
        background: linear-gradient(120deg, #12243c, #172d4d, #153b42);
        border: 1px solid #31516a;
        margin-bottom: 25px;
    }

    .hero h1 {
        font-size: 42px;
        color: #ffffff;
        margin-bottom: 5px;
    }

    .hero p {
        color: #b8c9dc;
        font-size: 16px;
    }

    .hero-label {
        color: #5ee6b0;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 2px;
    }

    div[data-testid="stMetric"] {
        background: #111d2d;
        border: 1px solid #263b52;
        padding: 18px;
        border-radius: 13px;
    }

    div[data-testid="stMetricLabel"] {
        color: #9fb2c9;
    }

    .section-title {
        color: #dceaff;
        font-size: 21px;
        font-weight: 700;
        margin-top: 15px;
        margin-bottom: 10px;
    }

    .footer {
        text-align: center;
        color: #8293aa;
        padding: 25px 0 10px 0;
        font-size: 13px;
    }

    .stButton button {
        border-radius: 9px;
    }
</style>
""", unsafe_allow_html=True)


# =========================================================
# HEADER
# =========================================================

st.markdown("""
<div class="hero">
    <div class="hero-label">CUSTOMER INTELLIGENCE PLATFORM</div>
    <h1>📊 CustomerIQ</h1>
    <p>
        Understand customer behaviour, discover valuable segments,
        and turn retail data into actionable business insights.
    </p>
</div>
""", unsafe_allow_html=True)


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.markdown("## ⚙️ Analysis Settings")
st.sidebar.caption("Configure your customer analytics workspace.")

uploaded_file = st.sidebar.file_uploader(
    "Upload Online Retail Dataset",
    type=["xlsx", "xls", "csv"],
    help="Upload the UCI Online Retail dataset or another file with the required columns."
)

n_clusters = st.sidebar.slider(
    "Number of Customer Segments",
    min_value=2,
    max_value=8,
    value=5,
    step=1
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 🧠 Analysis Method")
st.sidebar.info(
    "RFM Analysis + K-Means Clustering\n\n"
    "Recency · Frequency · Monetary"
)

st.sidebar.markdown("---")
st.sidebar.caption("CustomerIQ | Customer Segmentation & Analytics")


# =========================================================
# DATASET UPLOAD AND PROCESSING
# =========================================================

if uploaded_file is None:

    st.markdown("## Welcome to CustomerIQ")
    st.write(
        "Upload your retail transaction dataset to begin customer "
        "segmentation and business analysis."
    )

    st.markdown("### What you can explore")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 👥 Customer Segments")
        st.write("Identify customer groups using purchasing behaviour.")

    with col2:
        st.markdown("### 📈 RFM Analysis")
        st.write("Understand recency, frequency, and monetary value.")

    with col3:
        st.markdown("### 📊 Visual Analytics")
        st.write("Explore interactive charts and customer insights.")

    st.markdown("---")

    st.markdown("### 📂 Dataset")

    st.write(
        "You can download the Online Retail dataset from the "
        "University of California, Irvine."
    )

    st.link_button(
        "Download UCI Online Retail Dataset",
        "https://archive.ics.uci.edu/dataset/352/online+retail"
    )

    st.info(
        "Upload the downloaded Excel file using the sidebar to start."
    )

    st.stop()


# Process the uploaded data.
# Streamlit reruns this section when the cluster count changes.
try:
    file_bytes = uploaded_file.getvalue()

    # Use file content as well as settings to detect changed uploads.
    import hashlib

    upload_hash = hashlib.md5(file_bytes).hexdigest()
    analysis_key = f"{upload_hash}_{n_clusters}"

    if st.session_state.get("analysis_key") != analysis_key:

        with st.spinner("Cleaning data and discovering customer segments..."):

            from io import BytesIO

            file_copy = BytesIO(file_bytes)
            file_copy.name = uploaded_file.name

            raw_data = load_retail_data(file_copy)

            results = prepare_customer_segmentation(
                raw_data,
                n_clusters=n_clusters
            )

            st.session_state.analysis = results
            st.session_state.analysis_key = analysis_key
            st.session_state.source_name = uploaded_file.name

    results = st.session_state.analysis

except Exception as error:

    st.error("Unable to process the uploaded dataset.")
    st.exception(error)
    st.stop()


# =========================================================
# EXTRACT ANALYSIS RESULTS
# =========================================================

cleaned_data = results["cleaned_data"]
rfm = results["rfm"]
segmented = results["segmented"]
cluster_summary = results["cluster_summary"]
silhouette = results["silhouette"]

total_revenue = cleaned_data["TotalAmount"].sum()
total_transactions = cleaned_data["InvoiceNo"].nunique()
total_customers = segmented["CustomerID"].nunique()
average_order_value = (
    total_revenue / total_transactions
    if total_transactions else 0
)

segment_counts = (
    segmented["Segment"]
    .value_counts()
    .rename_axis("Segment")
    .reset_index(name="Customers")
)

st.caption(f"Dataset: {st.session_state.source_name}")


# =========================================================
# KEY PERFORMANCE INDICATORS
# =========================================================

st.markdown("## Business Overview")

m1, m2, m3, m4 = st.columns(4)

m1.metric(
    "Total Revenue",
    f"£{total_revenue:,.2f}"
)

m2.metric(
    "Total Customers",
    f"{total_customers:,}"
)

m3.metric(
    "Transactions",
    f"{total_transactions:,}"
)

m4.metric(
    "Average Order Value",
    f"£{average_order_value:,.2f}"
)

st.markdown("---")


# =========================================================
# DASHBOARD TABS
# =========================================================

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🏠 Overview",
    "👥 Customer Segments",
    "📊 RFM Analysis",
    "📈 Visual Analytics",
    "📥 Export Reports"
])


# =========================================================
# TAB 1 — OVERVIEW
# =========================================================

with tab1:

    st.markdown("## Business Performance Overview")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### Customer Segment Distribution")

        fig = px.pie(
            segment_counts,
            names="Segment",
            values="Customers",
            hole=0.55,
            title="Customer Distribution"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        st.markdown("### Revenue by Country")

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
            title="Top 10 Countries by Revenue",
            labels={
                "TotalAmount": "Revenue (£)",
                "Country": "Country"
            }
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            yaxis={"categoryorder": "total ascending"}
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Monthly Revenue Trend")

    monthly_revenue = cleaned_data.copy()

    monthly_revenue["Month"] = (
        monthly_revenue["InvoiceDate"].dt.to_period("M").astype(str)
    )

    monthly_revenue = (
        monthly_revenue.groupby("Month")["TotalAmount"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        monthly_revenue,
        x="Month",
        y="TotalAmount",
        markers=True,
        title="Monthly Revenue"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis_title="Month",
        yaxis_title="Revenue (£)"
    )

    st.plotly_chart(fig, use_container_width=True)


# =========================================================
# TAB 2 — CUSTOMER SEGMENTS
# =========================================================

with tab2:

    st.markdown("## Customer Segmentation")

    st.write(
        "Customers are grouped using their purchasing behaviour "
        "and RFM characteristics."
    )

    segment_table = (
        segmented.groupby("Segment")
        .agg(
            Customers=("CustomerID", "nunique"),
            Average_Recency=("Recency", "mean"),
            Average_Frequency=("Frequency", "mean"),
            Average_Monetary=("Monetary", "mean")
        )
        .reset_index()
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### Customer Frequency vs Spending")

        fig = px.scatter(
            segmented,
            x="Frequency",
            y="Monetary",
            color="Segment",
            hover_data=["CustomerID", "Recency"],
            title="Customer Purchasing Behaviour"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        st.markdown("### Customers per Segment")

        fig = px.bar(
            segment_table,
            x="Segment",
            y="Customers",
            color="Segment",
            title="Segment Size"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            showlegend=False
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Segment Performance Summary")

    st.dataframe(
        segment_table.round(2),
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# TAB 3 — RFM ANALYSIS
# =========================================================

with tab3:

    st.markdown("## RFM Customer Analysis")

    st.write(
        "RFM helps evaluate customers using three important dimensions:"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Recency", "Last Purchase")
    col2.metric("Frequency", "Purchase Count")
    col3.metric("Monetary", "Total Spending")

    st.markdown("### RFM Distribution")

    rfm_metric = st.selectbox(
        "Choose RFM Metric",
        ["Recency", "Frequency", "Monetary"]
    )

    fig = px.histogram(
        segmented,
        x=rfm_metric,
        color="Segment",
        nbins=40,
        title=f"Customer {rfm_metric} Distribution"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Average RFM Values by Segment")

    rfm_summary = (
        segmented.groupby("Segment")[
            ["Recency", "Frequency", "Monetary"]
        ]
        .mean()
        .round(2)
        .reset_index()
    )

    st.dataframe(
        rfm_summary,
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# TAB 4 — VISUAL ANALYTICS
# =========================================================

with tab4:

    st.markdown("## Advanced Visual Analytics")

    st.markdown("### 3D Customer Segmentation")

    fig = px.scatter_3d(
        segmented,
        x="Recency",
        y="Frequency",
        z="Monetary",
        color="Segment",
        hover_data=["CustomerID"],
        title="3D RFM Customer Clusters"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Clustering Model Evaluation")

    col1, col2 = st.columns(2)

    col1.metric(
        "Number of Clusters",
        str(n_clusters)
    )

    col2.metric(
        "Silhouette Score",
        f"{silhouette:.3f}"
    )

    st.caption(
        "The silhouette score measures how well-separated the clusters are. "
        "A higher score generally indicates better-defined clusters."
    )

    st.markdown("### Cluster Summary")

    st.dataframe(
        cluster_summary.round(2),
        use_container_width=True
    )


# =========================================================
# TAB 5 — EXPORT REPORTS
# =========================================================

with tab5:

    st.markdown("## Download Analysis Reports")

    st.write(
        "Export your customer segmentation results for "
        "further analysis and business reporting."
    )

    report1, report2, report3 = st.columns(3)

    with report1:

        st.markdown("### Customer Segments")

        st.download_button(
            "⬇️ Download Segmented Customers",
            data=segmented.to_csv(index=False).encode("utf-8"),
            file_name="customer_segments.csv",
            mime="text/csv",
            use_container_width=True
        )

    with report2:

        st.markdown("### RFM Report")

        st.download_button(
            "⬇️ Download RFM Report",
            data=rfm.to_csv(index=False).encode("utf-8"),
            file_name="customer_rfm_analysis.csv",
            mime="text/csv",
            use_container_width=True
        )

    with report3:

        st.markdown("### Segment Summary")

        st.download_button(
            "⬇️ Download Segment Summary",
            data=cluster_summary.to_csv(index=False).encode("utf-8"),
            file_name="segment_summary.csv",
            mime="text/csv",
            use_container_width=True
        )

    st.markdown("---")

    st.markdown("### Preview Segmented Customer Data")

    st.dataframe(
        segmented.head(100),
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    CustomerIQ · Customer Segmentation & Analytics<br>
    Built with Python, Machine Learning, Streamlit and Plotly
</div>
""", unsafe_allow_html=True)
