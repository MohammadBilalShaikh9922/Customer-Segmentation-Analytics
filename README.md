
# 📊 CustomerIQ — Customer Segmentation & Analytics

<p align="center">
  <strong>Transform retail transaction data into meaningful customer insights using Machine Learning.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" />
  <img src="https://img.shields.io/badge/Machine%20Learning-K--Means-orange" />
  <img src="https://img.shields.io/badge/Analytics-RFM-purple" />
  <img src="https://img.shields.io/badge/Dashboard-Streamlit-red?logo=streamlit" />
  <img src="https://img.shields.io/badge/Status-Deployed-brightgreen" />
</p>

---

## 🌐 Live Demo

<p align="center">
  <a href="https://customer-segmentation-analytics-n7z4leuyxbdn3nvbpobef5.streamlit.app/">
    <img src="https://img.shields.io/badge/🚀_Launch-CustomerIQ_Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  </a>
</p>

**Live Application:**  
https://customer-segmentation-analytics-n7z4leuyxbdn3nvbpobef5.streamlit.app/

Explore customer segmentation, RFM analysis, interactive visualisations, and downloadable reports directly in your browser.

---

## 🚀 Overview

**CustomerIQ** is an interactive customer segmentation and retail analytics platform that uses machine learning to identify customer groups based on their purchasing behaviour.

The project applies **Recency, Frequency, and Monetary (RFM) analysis** alongside the **K-Means clustering algorithm** to discover customer patterns and generate actionable business insights.

Users can upload retail transaction datasets, explore customer segments through interactive visualisations, evaluate clustering performance, and export analytical reports.

## ✨ Key Features

- 📂 **Dataset Upload:** Upload retail transaction data in Excel or CSV format.
- 🧹 **Data Preprocessing:** Handle missing values, duplicates, cancelled transactions, and invalid records.
- 👥 **Customer Segmentation:** Group customers using K-Means clustering.
- 📊 **RFM Analysis:** Analyse customer recency, frequency, and monetary value.
- 📈 **Interactive Dashboard:** Explore customer behaviour and business performance.
- 🌍 **Geographical Insights:** Identify top-performing countries by revenue.
- 📉 **Revenue Analytics:** Visualise monthly revenue trends.
- 🧠 **Model Evaluation:** Examine clustering quality using the silhouette score.
- 📥 **Report Export:** Download customer segments, RFM data, and cluster summaries.

## 🧠 Machine Learning Methodology

### 1. Data Preprocessing

The retail dataset is cleaned before analysis.

Processing includes:

- Removing duplicate records.
- Handling missing customer information.
- Excluding cancelled invoices.
- Removing transactions with invalid quantities or prices.
- Calculating transaction-level revenue.

### 2. RFM Analysis

Each customer is evaluated using three important metrics.

| Metric | Description |
|---|---|
| Recency | Number of days since the customer's last purchase |
| Frequency | Number of unique invoices associated with the customer |
| Monetary | Total amount spent by the customer |

### 3. K-Means Clustering

The customer RFM features are:

1. Transformed using `log1p` to reduce skewness.
2. Standardised using `StandardScaler`.
3. Grouped using the K-Means clustering algorithm.

The dashboard allows users to select between **2 and 8 customer clusters**.

Customer segment labels are assigned using relative RFM characteristics. These labels are descriptive interpretations of the clusters rather than fixed business classifications.

### 4. Model Evaluation

The Silhouette Score is used to evaluate how well-separated the generated customer clusters are.

A higher score generally indicates better-defined clusters.

## 📊 Dashboard Sections

| Section | Description |
|---|---|
| Overview | Revenue, customers, transactions, and business performance |
| Customer Segments | Customer groups and purchasing behaviour |
| RFM Analysis | Recency, Frequency, and Monetary distributions |
| Visual Analytics | Interactive 3D clusters and model evaluation |
| Export Reports | Download analytical results as CSV files |

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data processing and manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning and clustering |
| K-Means | Customer segmentation |
| Plotly | Interactive visualisations |
| Streamlit | Interactive web dashboard |
| Matplotlib | Exploratory data analysis |
| Jupyter | Data exploration and experimentation |
| OpenPyXL | Excel file processing |

## 📂 Project Structure

```text
Customer-Segmentation-Analytics/
│
├── app.py
├── segmentation.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── .gitkeep
│
├── notebooks/
│   └── customer_segmentation_analysis.py
│
└── assets/
    └── .gitkeep
```

## 📁 Dataset

This project uses the **Online Retail Dataset** from the UCI Machine Learning Repository.

**Dataset:** Online Retail

**Source:** University of California, Irvine

🔗 https://archive.ics.uci.edu/dataset/352/online+retail

The dataset contains retail transaction records, including invoice information, product details, quantities, prices, customer identifiers, and countries.

The dataset is not stored in this GitHub repository. Users upload it directly through the dashboard.

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/MohammadBilalShaikh9922/Customer-Segmentation-Analytics.git
```

### 2. Navigate to the Project Directory

```bash
cd Customer-Segmentation-Analytics
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**

```bash
venv\Scripts\activate
```

**Mac/Linux:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
streamlit run app.py
```

The dashboard will open in your browser.

### 6. Upload the Dataset

Download the Online Retail dataset from UCI and upload the Excel file using the dashboard sidebar.

## 📓 Jupyter Analysis

The exploratory analysis is available in:

```text
notebooks/customer_segmentation_analysis.py
```

This file uses interactive Python cells and can be opened in VS Code or another environment supporting `# %%` cells.

It includes:

- Dataset exploration
- Data cleaning
- Revenue analysis
- RFM feature generation
- K-Means clustering
- Customer segment visualisation
- Analytical report exports

## 📥 Exportable Reports

CustomerIQ supports downloading:

- `customer_segments.csv`
- `customer_rfm_analysis.csv`
- `segment_summary.csv`

These reports can be used for further analysis and business reporting.

## ⚠️ Limitations

- The results depend on the quality and completeness of the uploaded transaction data.
- K-Means requires the number of clusters to be selected in advance.
- Segment labels are heuristic descriptions of cluster characteristics.
- The silhouette score evaluates cluster separation, not business profitability.
- This project is an analytical demonstration and should not be treated as a complete production customer intelligence system.

## 🔮 Future Improvements

- Automated optimal cluster selection.
- Customer lifetime value estimation.
- Customer churn prediction.
- Interactive customer-level recommendations.
- Advanced customer retention analytics.
- Automated PDF business reports.
- More advanced clustering algorithms.
- Database integration and historical analysis.

## 👨‍💻 Author

**Mohammad Bilal Shaikh**

B.E. Computer Engineering Student

Marathwada Mitramandal Institute of Technology, Pune

**Areas of Interest:**

Artificial Intelligence · Machine Learning · Data Science · Data Analytics

<p>
  <a href="https://github.com/MohammadBilalShaikh9922">GitHub</a> ·
  <a href="https://www.linkedin.com/in/mohammad-bilal-shaikh-2a73b3327/">LinkedIn</a>
</p>

---

<p align="center">
  <strong>CustomerIQ — Turning Customer Data Into Business Intelligence.</strong>
</p>
