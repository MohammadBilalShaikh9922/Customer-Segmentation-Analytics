
import hashlib
from io import BytesIO

import streamlit as st
import pandas as pd
import plotly.express as px

from segmentation import (
    load_retail_data,
    prepare_customer_segmentation,
)


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="CustomerIQ | Intelligence Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# DESIGN SYSTEM
# =========================================================

GREEN = "#53f5a1"

SEGMENT_COLORS = [
    "#53f5a1",
    "#42b9ff",
    "#b58aff",
    "#ffbd69",
    "#ff718b",
    "#63e0d5",
    "#c4e66b",
    "#a6a6ff",
]


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

    :root {
        --bg: #070b0a;
        --panel: #101916;
        --green: #53f5a1;
        --text: #edf8f0;
        --muted: #91a59a;
    }

    html {
        scroll-behavior: smooth;
    }

    .stApp {
        background:
            radial-gradient(ellipse at 10% 0%, rgba(36,130,78,.13), transparent 35%),
            radial-gradient(ellipse at 90% 10%, rgba(31,103,83,.10), transparent 32%),
            #070b0a !important;
        color: var(--text);
        font-family: 'DM Sans', sans-serif;
    }

    /* Background grid */
    .stApp::before {
        content: "";
        position: fixed;
        inset: 0;
        pointer-events: none;
        z-index: 0;
        opacity: .17;
        background-image:
            linear-gradient(rgba(83,245,161,.035) 1px, transparent 1px),
            linear-gradient(90deg, rgba(83,245,161,.035) 1px, transparent 1px);
        background-size: 42px 42px;
    }

    /* Main page content */
    .block-container {
        padding-top: 2rem !important;
        padding-bottom: 3rem !important;
        max-width: 1550px;
        position: relative;
        z-index: 2;
    }

    /* Keep Streamlit content above background */
    [data-testid="stAppViewContainer"] {
        position: relative;
        z-index: 1;
    }

    [data-testid="stMain"] {
        position: relative;
        z-index: 2;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d1712, #080e0b);
        border-right: 1px solid rgba(83,245,161,.13);
    }

    [data-testid="stSidebar"] * {
        color: #dcebe1;
    }

    [data-testid="stSidebar"] h2 {
        font-family: 'Space Grotesk', sans-serif;
    }

    /* HERO HEADER - VISIBILITY FIX */
    .hero {
        display: block !important;
        visibility: visible !important;
        opacity: 1 !important;
        position: relative !important;
        z-index: 20 !important;
        isolation: isolate;
        width: 100%;
        box-sizing: border-box;
        overflow: hidden;
        padding: 38px 38px;
        margin: 0 0 28px 0;
        border: 1px solid rgba(83,245,161,.35);
        border-radius: 22px;
        background:
            radial-gradient(circle at 85% 20%, rgba(83,245,161,.20), transparent 30%),
            linear-gradient(120deg, #10271b, #101b17 50%, #11241b) !important;
        box-shadow:
            0 15px 60px rgba(0,0,0,.30),
            0 0 25px rgba(83,245,161,.05);
    }

    .hero::after {
        content: "";
        position: absolute;
        z-index: -1;
        width: 280px;
        height: 280px;
        right: -100px;
        top: -150px;
        border: 1px solid rgba(83,245,161,.25);
        border-radius: 50%;
        box-shadow:
            0 0 0 35px rgba(83,245,161,.025),
            0 0 0 70px rgba(83,245,161,.02);
        pointer-events: none;
    }

    .hero-tag {
        display: inline-flex;
        align-items: center;
        gap: 9px;
        padding: 8px 13px;
        border-radius: 30px;
        border: 1px solid rgba(83,245,161,.30);
        background: rgba(83,245,161,.09);
        color: #7dffbb !important;
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 2px;
    }

    .live-dot {
        width: 7px;
        height: 7px;
        display: inline-block;
        background: #53f5a1;
        border-radius: 50%;
        box-shadow: 0 0 12px #53f5a1;
        animation: pulse 1.8s infinite;
    }

    @keyframes pulse {
        0%, 100% {
            opacity: 1;
            box-shadow: 0 0 12px #53f5a1;
        }
        50% {
            opacity: .45;
            box-shadow: 0 0 3px #53f5a1;
        }
    }

    .hero h1 {
        display: block !important;
        visibility: visible !important;
        color: #ffffff !important;
        font-family: 'Space Grotesk', sans-serif;
        font-size: clamp(38px, 5vw, 60px);
        font-weight: 700;
        letter-spacing: -2px;
        line-height: 1.15;
        margin: 20px 0 8px 0;
    }

    .hero h1 span {
        color: #53f5a1 !important;
    }

    .hero p {
        color: #b8cfc0 !important;
        font-size: 15px;
        max-width: 680px;
        line-height: 1.7;
        margin-bottom: 0;
    }

    .hero-meta {
        display: flex;
        flex-wrap: wrap;
        gap: 9px;
        margin-top: 22px;
    }

    .hero-chip {
        border: 1px solid rgba(255,255,255,.11);
        background: rgba(255,255,255,.045);
        color: #d4e6da !important;
        padding: 8px 12px;
        border-radius: 8px;
        font-size: 11px;
    }

    /* KPI cards */
    .kpi-card {
        position: relative;
        overflow: hidden;
        min-height: 145px;
        padding: 20px;
        border: 1px solid rgba(83,245,161,.14);
        border-radius: 16px;
        background: linear-gradient(145deg, #132019, #0e1712);
        transition: all .25s ease;
    }

    .kpi-card:hover {
        transform: translateY(-5px);
        border-color: rgba(83,245,161,.6);
        box-shadow: 0 12px 35px rgba(44,224,128,.09);
    }

    .kpi-icon {
        font-size: 19px;
        margin-bottom: 10px;
    }

    .kpi-label {
        color: #92a69a;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 1px;
        text-transform: uppercase;
    }

    .kpi-value {
        color: #f0fff5;
        font-family: 'Space Grotesk', sans-serif;
        font-size: clamp(22px, 2.2vw, 30px);
        font-weight: 700;
        margin-top: 5px;
        overflow-wrap: anywhere;
    }

    .kpi-caption {
        color: #8aa493;
        font-size: 11px;
        margin-top: 5px;
    }

    /* Section headings */
    .section-heading {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 23px;
        font-weight: 700;
        color: #edf8f0;
        margin: 22px 0 5px 0;
    }

    .section-subtitle {
        font-size: 12px;
        color: #8fa69a;
        margin-bottom: 18px;
    }

    /* Panels */
    .info-panel {
        background: linear-gradient(145deg, #132019, #0e1712);
        border: 1px solid rgba(83,245,161,.13);
        border-radius: 15px;
        padding: 20px;
        margin-bottom: 15px;
    }

    .info-panel h3 {
        font-family: 'Space Grotesk', sans-serif;
        color: #eaf8ee;
        font-size: 17px;
        margin: 0 0 8px 0;
    }

    .info-panel p {
        color: #a3b9aa;
        font-size: 13px;
        line-height: 1.6;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: #0c1510;
        border: 1px solid rgba(83,245,161,.12);
        border-radius: 12px;
        padding: 7px;
        overflow-x: auto;
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 10px 15px;
        color: #9bb0a1;
        background: transparent;
        font-size: 12px;
    }

    .stTabs [aria-selected="true"] {
        background: rgba(83,245,161,.12) !important;
        color: #75ffb3 !important;
    }

    /* Buttons */
    .stButton button,
    .stDownloadButton button,
    .stLinkButton a {
        border-radius: 9px !important;
        border: 1px solid rgba(83,245,161,.28) !important;
        background: linear-gradient(110deg, #17452e, #123a28) !important;
        color: #8bffc0 !important;
        font-weight: 700 !important;
        transition: all .2s ease !important;
    }

    .stButton button:hover,
    .stDownloadButton button:hover,
    .stLinkButton a:hover {
        border-color: #53f5a1 !important;
        box-shadow: 0 0 20px rgba(83,245,161,.13);
        transform: translateY(-2px);
    }

    /* Inputs */
    .stTextInput input,
    .stSelectbox div[data-baseweb="select"],
    .stNumberInput input {
        background: #101b14 !important;
        border-color: rgba(83,245,161,.2) !important;
        color: white !important;
    }

    [data-testid="stFileUploader"] {
        background: rgba(83,245,161,.035);
        border: 1px dashed rgba(83,245,161,.35);
        border-radius: 12px;
        padding: 8px;
    }

    /* Dataframes */
    [data-testid="stDataFrame"] {
        border: 1px solid rgba(83,245,161,.13);
        border-radius: 12px;
        overflow: hidden;
    }

    div[data-testid="stMetric"] {
        background: #101916;
        border: 1px solid rgba(83,245,161,.14);
        border-radius: 13px;
        padding: 15px;
    }

    [data-testid="stAlert"] {
        border-radius: 12px;
    }

    /* Footer */
    .footer {
        border-top: 1px solid rgba(83,245,161,.12);
        margin-top: 45px;
        padding: 25px 0 10px;
        text-align: center;
        color: #82998a;
        font-size: 11px;
        letter-spacing: .4px;
    }

    .footer strong {
        color: #53f5a1;
    }

    /* Mobile */
    @media(max-width: 768px) {
        .hero {
            padding: 25px 20px;
            border-radius: 16px;
        }

        .hero h1 {
            letter-spacing: -1px;
        }

        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }

        .kpi-card {
            min-height: 125px;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# REUSABLE UI FUNCTIONS
# =========================================================

def section_heading(title, subtitle=""):
    st.markdown(
        f"""
        <div class="section-heading">{title}</div>
        <div class="section-subtitle">{subtitle}</div>
        """,
        unsafe_allow_html=True,
    )


def kpi_card(icon, label, value, caption):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-icon">{icon}</div>
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-caption">{caption}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def style_chart(fig, height=370):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="DM Sans, sans-serif",
            color="#b5c9bb",
            size=11,
        ),
        title_font=dict(
            family="Space Grotesk, sans-serif",
            size=16,
            color="#edf8f0",
        ),
        margin=dict(l=15, r=15, t=55, b=15),
        height=height,
        hoverlabel=dict(
            bgcolor="#14221b",
            bordercolor="#53f5a1",
            font_color="#ffffff",
        ),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(size=10),
        ),
    )

    fig.update_xaxes(
        gridcolor="rgba(150,190,160,0.09)",
        zerolinecolor="rgba(150,190,160,0.1)",
    )

    fig.update_yaxes(
        gridcolor="rgba(150,190,160,0.09)",
        zerolinecolor="rgba(150,190,160,0.1)",
    )

    return fig


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.markdown(
    """
    <div style="padding:10px 0 20px;">
        <div style="font-size:25px;font-weight:800;color:#53f5a1;">
            ◈ CustomerIQ
        </div>
        <div style="font-size:10px;letter-spacing:2px;color:#82978a;">
            INTELLIGENCE WORKSPACE
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.sidebar.markdown("### ⚙️ Workspace Settings")

uploaded_file = st.sidebar.file_uploader(
    "Upload retail dataset",
    type=["xlsx", "xls", "csv"],
    help="Upload the UCI Online Retail dataset or a compatible dataset.",
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 🧠 Segmentation Engine")

n_clusters = st.sidebar.slider(
    "Customer cluster count",
    min_value=2,
    max_value=8,
    value=5,
    step=1,
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 📡 System Information")

st.sidebar.markdown(
    """
    <div class="info-panel">
        <p style="margin:0;color:#53f5a1;font-weight:700;">
            ● ANALYTICS ENGINE
        </p>
        <p style="margin:5px 0 0;">
            RFM + K-Means<br>
            StandardScaler<br>
            Interactive Plotly
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.sidebar.caption("CustomerIQ · Analytics Platform")



# =========================================================
# HERO HEADER
# =========================================================

st.markdown(
    """
    <div class="hero">
        <div class="hero-tag">
            <span class="live-dot"></span>
            CUSTOMER INTELLIGENCE SYSTEM
        </div>

        <h1>Customer<span>IQ.</span></h1>

        <p>
            Decode customer behaviour. Discover valuable segments.
            Transform retail transactions into intelligent business decisions.
        </p>

        <div class="hero-meta">
            <span class="hero-chip">✦ Machine Learning</span>
            <span class="hero-chip">◈ RFM Intelligence</span>
            <span class="hero-chip">⌁ Interactive Analytics</span>
            <span class="hero-chip">● Live Dashboard</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# EMPTY STATE
# =========================================================

if uploaded_file is None:

    section_heading(
        "Welcome to your intelligence workspace",
        "Upload a retail dataset to activate the customer analytics engine.",
    )

    st.markdown(
        """
        <div class="info-panel">
            <h3>◈ Your customer intelligence starts here</h3>
            <p>
                CustomerIQ analyses retail transactions, discovers customer
                groups and generates useful insights through machine learning.
                Upload your dataset to explore the complete analytics workspace.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="info-panel">
                <h3>👥 Customer Discovery</h3>
                <p>Identify valuable customers and understand purchasing patterns.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="info-panel">
                <h3>📊 RFM Intelligence</h3>
                <p>Analyse recency, frequency and monetary value.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            """
            <div class="info-panel">
                <h3>📈 Visual Analytics</h3>
                <p>Explore interactive charts and customer cluster insights.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("### 📂 Get the dataset")

    st.write(
        "Download the Online Retail dataset from the UCI Machine Learning Repository."
    )

    st.link_button(
        "Download UCI Online Retail Dataset ↗",
        "https://archive.ics.uci.edu/dataset/352/online+retail",
    )

    st.info(
        "Upload your Excel or CSV dataset using the sidebar to begin."
    )

    st.markdown(
        """
        <div class="footer">
            <strong>CustomerIQ</strong> · Turning Customer Data Into Intelligence
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.stop()


# =========================================================
# DATA PROCESSING
# =========================================================

try:
    file_bytes = uploaded_file.getvalue()
    upload_hash = hashlib.md5(file_bytes).hexdigest()
    analysis_key = f"{upload_hash}_{n_clusters}"

    if st.session_state.get("analysis_key") != analysis_key:

        with st.spinner("◈ CustomerIQ is analysing your retail data..."):

            file_copy = BytesIO(file_bytes)
            file_copy.name = uploaded_file.name

            raw_data = load_retail_data(file_copy)

            results = prepare_customer_segmentation(
                raw_data,
                n_clusters=n_clusters,
            )

            st.session_state.analysis = results
            st.session_state.analysis_key = analysis_key
            st.session_state.source_name = uploaded_file.name

    results = st.session_state.analysis

except Exception as error:

    st.error("CustomerIQ could not process this dataset.")
    st.exception(error)

    st.info(
        "Check that the uploaded file contains the required retail columns "
        "and is a valid Excel or CSV file."
    )

    st.stop()


# =========================================================
# EXTRACT RESULTS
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
    if total_transactions > 0
    else 0
)

segment_counts = (
    segmented["Segment"]
    .value_counts()
    .rename_axis("Segment")
    .reset_index(name="Customers")
)

segment_table = (
    segmented.groupby("Segment")
    .agg(
        Customers=("CustomerID", "nunique"),
        Average_Recency=("Recency", "mean"),
        Average_Frequency=("Frequency", "mean"),
        Average_Monetary=("Monetary", "mean"),
    )
    .reset_index()
)


# =========================================================
# DATASET STATUS BAR
# =========================================================

st.markdown(
    f"""
    <div style="
        display:flex;
        justify-content:space-between;
        align-items:center;
        flex-wrap:wrap;
        gap:10px;
        background:#101916;
        border:1px solid rgba(83,245,161,.15);
        border-radius:10px;
        padding:12px 16px;
        margin-bottom:20px;
    ">
        <span style="font-size:12px;color:#a9bdb0;">
            📁 {st.session_state.source_name}
        </span>
        <span style="font-size:11px;color:#53f5a1;font-weight:700;">
            ● ANALYSIS COMPLETED
        </span>
    </div>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# KPI DASHBOARD
# =========================================================

section_heading(
    "Business Overview",
    "Your retail performance at a glance.",
)

m1, m2, m3, m4 = st.columns(4)

with m1:
    kpi_card(
        "💰",
        "Total Revenue",
        f"£{total_revenue:,.0f}",
        "Total recorded sales",
    )

with m2:
    kpi_card(
        "👥",
        "Total Customers",
        f"{total_customers:,}",
        "Unique customer profiles",
    )

with m3:
    kpi_card(
        "🧾",
        "Transactions",
        f"{total_transactions:,}",
        "Unique invoices",
    )

with m4:
    kpi_card(
        "📦",
        "Average Order Value",
        f"£{average_order_value:,.2f}",
        "Revenue per invoice",
    )


# =========================================================
# DASHBOARD NAVIGATION
# =========================================================

st.markdown("<br>", unsafe_allow_html=True)

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "◈ Overview",
        "♙ Customer Segments",
        "⌁ RFM Intelligence",
        "✧ Visual Analytics",
        "⇩ Export Reports",
    ]
)


# =========================================================
# TAB 1 — OVERVIEW
# =========================================================

with tab1:

    section_heading(
        "Performance Intelligence",
        "Explore revenue distribution and customer composition.",
    )

    col1, col2 = st.columns(2)

    with col1:

        fig = px.pie(
            segment_counts,
            names="Segment",
            values="Customers",
            hole=0.62,
            color_discrete_sequence=SEGMENT_COLORS,
            title="Customer Segment Distribution",
        )

        fig.update_traces(
            textposition="outside",
            textinfo="percent",
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True,
        )

    with col2:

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
            color="TotalAmount",
            color_continuous_scale=["#153b29", "#53f5a1"],
            title="Top 10 Countries by Revenue",
            labels={
                "TotalAmount": "Revenue (£)",
                "Country": "Country",
            },
        )

        fig.update_layout(coloraxis_showscale=False)
        fig.update_yaxes(categoryorder="total ascending")

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True,
        )

    st.markdown("---")

    section_heading(
        "Revenue Timeline",
        "Monthly retail revenue performance across the dataset.",
    )

    monthly_revenue = cleaned_data.copy()

    monthly_revenue["Month"] = (
        monthly_revenue["InvoiceDate"]
        .dt.to_period("M")
        .astype(str)
    )

    monthly_revenue = (
        monthly_revenue.groupby("Month")["TotalAmount"]
        .sum()
        .reset_index()
    )

    fig = px.area(
        monthly_revenue,
        x="Month",
        y="TotalAmount",
        markers=True,
        title="Monthly Revenue Evolution",
    )

    fig.update_traces(
        line=dict(color="#53f5a1", width=3),
        fillcolor="rgba(83,245,161,.12)",
    )

    st.plotly_chart(
        style_chart(fig, height=400),
        use_container_width=True,
    )


# =========================================================
# TAB 2 — CUSTOMER SEGMENTS
# =========================================================

with tab2:

    section_heading(
        "Customer Segmentation",
        "Discover how your customers behave and contribute to revenue.",
    )

    col1, col2 = st.columns(2)

    with col1:

        fig = px.scatter(
            segmented,
            x="Frequency",
            y="Monetary",
            color="Segment",
            color_discrete_sequence=SEGMENT_COLORS,
            hover_data=["CustomerID", "Recency"],
            title="Purchase Frequency vs Customer Spending",
        )

        fig.update_traces(
            marker=dict(size=8, opacity=0.75),
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True,
        )

    with col2:

        fig = px.bar(
            segment_table.sort_values(
                "Customers",
                ascending=True,
            ),
            x="Customers",
            y="Segment",
            orientation="h",
            color="Segment",
            color_discrete_sequence=SEGMENT_COLORS,
            title="Customers Across Segments",
        )

        fig.update_layout(showlegend=False)

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True,
        )

    st.markdown("---")

    section_heading(
        "Segment Performance",
        "Compare the average customer behaviour across discovered groups.",
    )

    display_table = segment_table.rename(
        columns={
            "Average_Recency": "Avg. Recency",
            "Average_Frequency": "Avg. Frequency",
            "Average_Monetary": "Avg. Monetary",
        }
    )

    st.dataframe(
        display_table.round(2),
        use_container_width=True,
        hide_index=True,
    )

    st.markdown("### Segment Profiles")

    for _, row in segment_table.iterrows():

        with st.expander(
            f"◈ {row['Segment']} · {int(row['Customers']):,} customers"
        ):

            a, b, c = st.columns(3)

            a.metric(
                "Average Recency",
                f"{row['Average_Recency']:.1f} days",
            )

            b.metric(
                "Average Frequency",
                f"{row['Average_Frequency']:.1f}",
            )

            c.metric(
                "Average Monetary",
                f"£{row['Average_Monetary']:,.2f}",
            )


# =========================================================
# TAB 3 — RFM INTELLIGENCE
# =========================================================

with tab3:

    section_heading(
        "RFM Intelligence",
        "Understand customer value through Recency, Frequency and Monetary metrics.",
    )

    a, b, c = st.columns(3)

    with a:
        st.markdown(
            """
            <div class="info-panel">
                <h3>◷ Recency</h3>
                <p>How recently a customer made a purchase.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with b:
        st.markdown(
            """
            <div class="info-panel">
                <h3>↻ Frequency</h3>
                <p>How often a customer makes purchases.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c:
        st.markdown(
            """
            <div class="info-panel">
                <h3>£ Monetary</h3>
                <p>How much a customer spends.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("---")

    selected_metric = st.selectbox(
        "Select an RFM dimension",
        ["Recency", "Frequency", "Monetary"],
    )

    fig = px.histogram(
        segmented,
        x=selected_metric,
        color="Segment",
        color_discrete_sequence=SEGMENT_COLORS,
        nbins=40,
        title=f"{selected_metric} Distribution Across Customers",
        marginal="box",
    )

    st.plotly_chart(
        style_chart(fig, height=420),
        use_container_width=True,
    )

    st.markdown("### Average RFM Profile")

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
        hide_index=True,
    )


# =========================================================
# TAB 4 — VISUAL ANALYTICS
# =========================================================

with tab4:

    section_heading(
        "Advanced Visual Analytics",
        "Explore the structure and quality of your customer clusters.",
    )

    fig = px.scatter_3d(
        segmented,
        x="Recency",
        y="Frequency",
        z="Monetary",
        color="Segment",
        color_discrete_sequence=SEGMENT_COLORS,
        hover_data=["CustomerID"],
        title="Three-Dimensional Customer Cluster Map",
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        height=600,
        margin=dict(l=0, r=0, t=60, b=0),
        scene=dict(
            bgcolor="rgba(0,0,0,0)",
            xaxis=dict(
                title="Recency",
                gridcolor="rgba(83,245,161,.12)",
            ),
            yaxis=dict(
                title="Frequency",
                gridcolor="rgba(83,245,161,.12)",
            ),
            zaxis=dict(
                title="Monetary",
                gridcolor="rgba(83,245,161,.12)",
            ),
        ),
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

    st.markdown("---")

    section_heading(
        "Model Performance",
        "Review the selected clustering configuration.",
    )

    col1, col2 = st.columns(2)

    with col1:
        kpi_card(
            "◈",
            "Active Clusters",
            str(n_clusters),
            "K-Means configuration",
        )

    with col2:
        kpi_card(
            "✧",
            "Silhouette Score",
            f"{silhouette:.3f}",
            "Cluster separation metric",
        )

    st.info(
        "The silhouette score evaluates how well-separated the clusters are. "
        "It is a clustering-quality measure, not a measure of business profitability."
    )

    st.markdown("### Cluster Summary")

    st.dataframe(
        cluster_summary.round(2),
        use_container_width=True,
    )


# =========================================================
# TAB 5 — EXPORT REPORTS
# =========================================================

with tab5:

    section_heading(
        "Export Intelligence Reports",
        "Download your analytical results for further exploration.",
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown(
            """
            <div class="info-panel">
                <h3>👥 Customer Segments</h3>
                <p>Customer-level clustering results and segment labels.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.download_button(
            "⬇ Download Customer Segments",
            data=segmented.to_csv(index=False).encode("utf-8"),
            file_name="customer_segments.csv",
            mime="text/csv",
            use_container_width=True,
        )

    with col2:

        st.markdown(
            """
            <div class="info-panel">
                <h3>📊 RFM Report</h3>
                <p>Customer recency, frequency and monetary measurements.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.download_button(
            "⬇ Download RFM Report",
            data=rfm.to_csv(index=False).encode("utf-8"),
            file_name="customer_rfm_analysis.csv",
            mime="text/csv",
            use_container_width=True,
        )

    with col3:

        st.markdown(
            """
            <div class="info-panel">
                <h3>◈ Segment Summary</h3>
                <p>Aggregated performance information for customer clusters.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.download_button(
            "⬇ Download Segment Summary",
            data=cluster_summary.to_csv(index=False).encode("utf-8"),
            file_name="segment_summary.csv",
            mime="text/csv",
            use_container_width=True,
        )

    st.markdown("---")

    section_heading(
        "Customer Data Preview",
        "Preview the first 100 classified customer records.",
    )

    st.dataframe(
        segmented.head(100),
        use_container_width=True,
        hide_index=True,
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown(
    """
    <div class="footer">
        <strong>◈ CustomerIQ</strong><br><br>
        CUSTOMER SEGMENTATION & ANALYTICS<br>
        Powered by Python · Machine Learning · Streamlit · Plotly
    </div>
    """,
    unsafe_allow_html=True,
)
