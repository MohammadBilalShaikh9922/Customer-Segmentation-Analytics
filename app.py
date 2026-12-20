
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from segmentation import (
    load_retail_data,
    prepare_customer_segmentation,
)


st.set_page_config(
    page_title="CustomerIQ | Customer Analytics",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------- PAGE STYLE ----------------

st.markdown("""
<style>
    .stApp {
        background: #080D18;
        color: #F1F5F9;
    }

    [data-testid="stSidebar"] {
        background: #101827;
        border-right: 1px solid #263449;
    }

    .hero {
        background: linear-gradient(120deg, #111C31, #102B39);
        padding: 32px;
        border-radius: 18px;
        border: 1px solid #24465A;
        margin-bottom: 24px;
    }

    .hero h1 {
        color: #67E8F9;
        font-size: 38px;
        margin-bottom: 8px;
    }

    .hero p {
        color: #CBD5E1;
        font-size: 16px;
    }

    .metric-card {
        background: #111C2D;
        border: 1px solid #263A50;
        border-radius: 14px;
        padding: 18px;
        margin-bottom: 10px;
    }

    .metric-label {
        color: #94A3B8;
        font-size: 13px;
    }

    .metric-value {
        color: #67E8F9;
        font-size: 27px;
        font-weight: 700;
    }

    .section-title {
        color: #67E8F9;
        font-size: 23px;
        font-weight: 700;
        margin-top: 20px;
        margin-bottom: 12px;
    }

    div[data-testid="stMetric"] {
        background: #111C2D;
        padding: 16px;
        border-radius: 12px;
        border: 1px solid #263A50;
    }

    .stButton button {
        border-radius: 9px;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "source_name" not in st.session_state:
    st.session_state.source_name = None


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>👥 CustomerIQ</h1>
    <p>AI-Powered Customer Segmentation & Business Intelligence</p>
    <p>
        Discover customer behaviour, identify valuable segments,
        and turn retail transaction data into actionable insights.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

st.sidebar.markdown("## CUSTOMERIQ")
st.sidebar.caption("CUSTOMER ANALYTICS PLATFORM")

st.sidebar.markdown("---")

uploaded_file = st.sidebar.file_uploader(
    "Upload Online Retail Dataset",
    type=["xlsx", "xls", "csv"],
    help="Upload the UCI Online Retail dataset."
)

n_clusters = st.sidebar.slider(
    "Number of customer clusters",
    min_value=2,
    max_value=8,
    value=5
)

st.sidebar.markdown("---")

st.sidebar.info(
    "Upload a retail transaction dataset to begin "
    "customer segmentation."
)

st.sidebar.caption(
    "Powered by Python · RFM Analysis · K-Means"
)


# ---------------- DATA PROCESSING ----------------

if uploaded_file is not None:

    current_name = uploaded_file.name

    should_process = (
        st.session_state.analysis is None
        or st.session_state.source_name != current_name
        or st.session_state.get("previous_clusters") != n_clusters
    )

    if should_process:

        try:
            with st.spinner(
                "Cleaning transactions and analysing customers..."
            ):

                uploaded_file.seek(0)

                raw_data = load_retail_data(uploaded_file)

                analysis = prepare_customer_segmentation(
                    raw_data,
                    n_clusters=n_clusters
                )

                st.session_state.analysis = analysis
                st.session_state.source_name = current_name
                st.session_state.previous_clusters = n_clusters

        except Exception as error:
            st.error(f"Unable to process dataset: {error}")
            st.stop()

else:

    st.session_state.analysis = None
    st.session_state.source_name = None


# ---------------- EMPTY STATE ----------------

if st.session_state.analysis is None:

    st.markdown("## Welcome to CustomerIQ")

    st.write(
        "Upload your Online Retail dataset from the sidebar "
        "to explore customer behaviour and discover customer segments."
    )

    st.markdown("### What you can explore")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info(
            "**RFM Analysis**\n\n"
            "Understand customer recency, frequency, and spending."
        )

    with col2:
        st.info(
            "**Customer Clustering**\n\n"
            "Group customers using the K-Means algorithm."
        )

    with col3:
        st.info(
            "**Business Intelligence**\n\n"
            "Explore customer segments through interactive charts."
        )

    st.markdown("### Dataset")

    st.markdown(
        "[Download the UCI Online Retail dataset]"
        "(https://archive.ics.uci.edu/dataset/352/online+retail)"
    )

    st.stop()


# ---------------- RESULTS ----------------

analysis = st.session_state.analysis

cleaned = analysis["cleaned_data"]
rfm = analysis["rfm"]
segmented = analysis["segmented"]
summary = analysis["cluster_summary"]
silhouette = analysis["silhouette"]


# ---------------- METRICS ----------------

st.markdown("## 📊 Business Overview")

total_transactions = len(cleaned)
total_customers = segmented["CustomerID"].nunique()
total_revenue = cleaned["TotalAmount"].sum()
average_order_value = (
    cleaned["TotalAmount"].sum()
    / cleaned["InvoiceNo"].nunique()
)

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Valid Transactions",
    f"{total_transactions:,}"
)

c2.metric(
    "Unique Customers",
    f"{total_customers:,}"
)

c3.metric(
    "Total Revenue",
    f"£{total_revenue:,.2f}"
)

c4.metric(
    "Average Order Value",
    f"£{average_order_value:,.2f}"
)


# ---------------- TABS ----------------

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📈 Overview",
    "👥 Customer Segments",
    "🧠 RFM Analysis",
    "📊 Visual Analytics",
    "📥 Export Reports",
])


# ---------------- OVERVIEW ----------------

with tab1:

    st.markdown("### Customer Analytics Overview")

    left, right = st.columns(2)

    with left:

        segment_counts = (
            segmented["Segment"]
            .value_counts()
            .reset_index()
        )

        segment_counts.columns = ["Segment", "Customers"]

        fig = px.pie(
            segment_counts,
            names="Segment",
            values="Customers",
            hole=0.55,
            title="Customer Segment Distribution"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:

        country_sales = (
            cleaned.groupby("Country")["TotalAmount"]
            .sum()
            .nlargest(10)
            .reset_index()
        )

        fig = px.bar(
            country_sales,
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
            yaxis={"categoryorder": "total ascending"}
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Revenue Trend")

    monthly = cleaned.copy()

    monthly["Month"] = (
        monthly["InvoiceDate"].dt.to_period("M").astype(str)
    )

    monthly_sales = (
        monthly.groupby("Month")["TotalAmount"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        monthly_sales,
        x="Month",
        y="TotalAmount",
        markers=True,
        title="Monthly Revenue Trend"
    )

    fig.update_layout(template="plotly_dark")

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Revenue is calculated from valid transaction quantities "
        "multiplied by unit prices."
    )


# ---------------- CUSTOMER SEGMENTS ----------------

with tab2:

    st.markdown("### Customer Segmentation")

    segment_counts = (
        segmented.groupby("Segment")
        .agg(
            Customers=("CustomerID", "count"),
            Average_Recency=("Recency", "mean"),
            Average_Frequency=("Frequency", "mean"),
            Average_Monetary=("Monetary", "mean")
        )
        .reset_index()
    )

    st.dataframe(
        segment_counts.round(2),
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### Customer Cluster Distribution")

    fig = px.scatter(
        segmented,
        x="Frequency",
        y="Monetary",
        color="Segment",
        size="Monetary",
        hover_data=["CustomerID", "Recency"],
        title="Customer Segments: Frequency vs Monetary"
    )

    fig.update_layout(template="plotly_dark")

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Segment Characteristics")

    st.dataframe(
        summary.reset_index().round(2),
        use_container_width=True,
        hide_index=True
    )


# ---------------- RFM ANALYSIS ----------------

with tab3:

    st.markdown("### Recency, Frequency & Monetary Analysis")

    st.write(
        "**Recency:** Number of days since the customer's last purchase."
    )

    st.write(
        "**Frequency:** Number of distinct invoices purchased by a customer."
    )

    st.write(
        "**Monetary:** Total amount spent by a customer."
    )

    r1, r2, r3 = st.columns(3)

    r1.metric(
        "Average Recency",
        f"{rfm['Recency'].mean():.1f} days"
    )

    r2.metric(
        "Average Frequency",
        f"{rfm['Frequency'].mean():.1f}"
    )

    r3.metric(
        "Average Monetary",
        f"£{rfm['Monetary'].mean():,.2f}"
    )

    fig = px.histogram(
        rfm,
        x="Recency",
        nbins=30,
        title="Customer Recency Distribution"
    )

    fig.update_layout(template="plotly_dark")

    st.plotly_chart(fig, use_container_width=True)

    fig = px.histogram(
        rfm,
        x="Frequency",
        nbins=30,
        title="Customer Purchase Frequency"
    )

    fig.update_layout(template="plotly_dark")

    st.plotly_chart(fig, use_container_width=True)

    fig = px.histogram(
        rfm,
        x="Monetary",
        nbins=30,
        title="Customer Spending Distribution"
    )

    fig.update_layout(template="plotly_dark")

    st.plotly_chart(fig, use_container_width=True)


# ---------------- VISUAL ANALYTICS ----------------

with tab4:

    st.markdown("### Customer Intelligence")

    fig = px.scatter_3d(
        segmented,
        x="Recency",
        y="Frequency",
        z="Monetary",
        color="Segment",
        hover_data=["CustomerID"],
        title="3D Customer Segmentation"
    )

    fig.update_layout(template="plotly_dark")

    st.plotly_chart(fig, use_container_width=True)

    fig = px.bar(
        segment_counts,
        x="Segment",
        y="Customers",
        color="Segment",
        title="Customers by Segment"
    )

    fig.update_layout(
        template="plotly_dark",
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Clustering Quality")

    if silhouette is not None:
        st.metric(
            "Silhouette Score",
            f"{silhouette:.4f}"
        )

        st.caption(
            "A higher silhouette score generally indicates "
            "better separation between clusters. Interpret it "
            "alongside the segment profiles."
        )
    else:
        st.warning(
            "Silhouette score could not be calculated."
        )


# ---------------- EXPORT REPORTS ----------------

with tab5:

    st.markdown("### Download Customer Intelligence Reports")

    st.write(
        "Export the customer segmentation results for "
        "further analysis and reporting."
    )

    customer_csv = segmented.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇️ Download Customer Segmentation Report",
        data=customer_csv,
        file_name="customer_segmentation_report.csv",
        mime="text/csv",
        use_container_width=True
    )

    summary_csv = segment_counts.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇️ Download Segment Summary",
        data=summary_csv,
        file_name="customer_segment_summary.csv",
        mime="text/csv",
        use_container_width=True
    )

    rfm_csv = rfm.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇️ Download RFM Analysis",
        data=rfm_csv,
        file_name="customer_rfm_analysis.csv",
        mime="text/csv",
        use_container_width=True
    )


# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown("""
<div style="text-align:center; color:#94A3B8; padding:15px;">
    <strong style="color:#67E8F9;">CustomerIQ</strong><br>
    Turning Customer Data into Business Intelligence.<br>
    Built with Python, Machine Learning and Streamlit.
</div>
""", unsafe_allow_html=True)
