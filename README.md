
# 👥 CustomerIQ — Customer Segmentation & Analytics

### AI-Powered Customer Behaviour Analysis and Business Intelligence

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![Machine Learning](https://img.shields.io/badge/Machine_Learning-K--Means-00A98F?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit)
![Status](https://img.shields.io/badge/Status-Development-orange?style=for-the-badge)

> Transforming retail transaction data into meaningful customer insights.

---

## 🚀 Project Overview

CustomerIQ is a customer segmentation and analytics application that analyses retail purchasing behaviour using **RFM analysis and K-Means clustering**.

The application groups customers according to:

- **Recency:** How recently a customer purchased.
- **Frequency:** How often a customer purchased.
- **Monetary:** How much a customer spent.

The goal is to help businesses understand customer behaviour, identify valuable customer groups, and explore purchasing patterns through interactive analytics.

## ✨ Key Features

- Retail transaction data upload.
- Data cleaning and preprocessing.
- Exploratory Data Analysis.
- Recency, Frequency and Monetary analysis.
- K-Means customer clustering.
- Customer segment profiles.
- Elbow Method and Silhouette Score analysis.
- Interactive Plotly visualisations.
- Revenue and customer analytics.
- Downloadable customer segmentation reports.

## 🧠 Machine Learning Methodology

The project follows this workflow:

1. Load the retail transaction dataset.
2. Remove duplicates and invalid records.
3. Exclude cancelled invoices and non-positive sales.
4. Calculate customer-level RFM metrics.
5. Apply log transformation to reduce skew.
6. Standardise the RFM features.
7. Train a K-Means clustering model.
8. Profile and label the resulting customer groups.
9. Visualise and export customer segments.

### Customer Segmentation

The model assigns customers to clusters based on purchasing behaviour.

Example segment names include:

- Champions
- Loyal Customers
- Potential Loyalists
- Promising Customers
- Needs Attention
- At Risk Customers
- Lost / Low Engagement

Segment names are descriptive labels based on relative cluster profiles, not guaranteed business classifications.

## 📊 Analytics Dashboard

The Streamlit application contains five main sections:

| Section | Description |
|---|---|
| Overview | Customer and revenue analytics |
| Customer Segments | Customer clusters and segment profiles |
| RFM Analysis | Recency, Frequency and Monetary insights |
| Visual Analytics | Interactive 2D and 3D charts |
| Export Reports | Downloadable customer analysis reports |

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

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| Jupyter | Data analysis |
| Pandas | Data manipulation |
| NumPy | Numerical computing |
| Scikit-learn | K-Means clustering |
| Plotly | Interactive visualisation |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| Streamlit | Interactive dashboard |
| OpenPyXL | Excel file processing |
| Git & GitHub | Version control |

## 📥 Dataset

This project uses the **Online Retail Dataset** from the UCI Machine Learning Repository.

Dataset source:

https://archive.ics.uci.edu/dataset/352/online+retail

The dataset contains retail transactions with invoice details, product information, quantities, dates, prices, customer IDs, and countries.

Upload the Excel file directly through the application.

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/MohammadBilalShaikh9922/Customer-Segmentation-Analytics.git
```

### 2. Navigate to the project

```bash
cd Customer-Segmentation-Analytics
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

macOS/Linux:

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Start the application

```bash
streamlit run app.py
```

Open:

```text
http://localhost:8501
```

## 📈 Model Evaluation

The project explores the clustering quality using:

- **Elbow Method:** Helps identify a suitable number of clusters.
- **Silhouette Score:** Measures how well-separated the resulting clusters are.

The number of clusters can be adjusted from the dashboard.

## ⚠️ Important Notes

- The project is an educational customer analytics demonstration.
- Customer segments depend on the uploaded dataset and selected cluster count.
- Cluster labels are assigned using relative RFM characteristics.
- The dataset is historical and does not represent live customer activity.
- Results should be interpreted in the context of the dataset and business requirements.

## 🔮 Future Improvements

- Advanced RFM scoring and rule-based segmentation.
- Customer lifetime value estimation.
- Customer churn prediction.
- Purchase behaviour forecasting.
- Automated business recommendations.
- Model persistence and comparison.
- More advanced customer analytics.

## 👨‍💻 Author

**Mohammad Bilal Shaikh**

Computer Engineering Student | AI & Machine Learning | Data Analytics

- GitHub: https://github.com/MohammadBilalShaikh9922
- Portfolio: https://mohammad-bilal-portfolio.onrender.com
- LinkedIn: https://www.linkedin.com/in/mohammad-bilal-shaikh-2a73b3327/
- Email: bilalshaikh1339@gmail.com

---

**CustomerIQ — Turning Customer Data into Business Intelligence.**
