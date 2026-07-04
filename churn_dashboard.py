import streamlit as st
import pandas as pd
import os

# -------------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------------

st.set_page_config(
    page_title="Customer Churn Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------------------------------
# LOAD DATA
# -------------------------------------------------------

BASE_DIR = os.path.dirname(__file__)

data_path = os.path.join(BASE_DIR, "data", "customer_churn.csv")

df = pd.read_csv(data_path)

# -------------------------------------------------------
# KPI CALCULATIONS
# -------------------------------------------------------

total_customers = len(df)

churn_customers = len(df[df["Churn"] == "Yes"])

active_customers = total_customers - churn_customers

churn_rate = (churn_customers / total_customers) * 100

avg_monthly = df["MonthlyCharges"].mean()

avg_tenure = df["tenure"].mean()

# -------------------------------------------------------
# SIDEBAR
# -------------------------------------------------------

st.sidebar.title("📊 Customer Churn Dashboard")

menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Overview",
        "👤 Customer Analysis",
        "📦 Service Analysis",
        "🤖 Model Performance",
        "📈 Executive Insights"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
    """
Customer Churn Prediction

Model :
Logistic Regression

Dataset :
Telco Customer Churn
"""
)

# -------------------------------------------------------
# OVERVIEW PAGE
# -------------------------------------------------------

if menu == "🏠 Overview":

    st.title("📊 Customer Churn Analytics Dashboard")

    st.markdown(
        """
Welcome to the **Customer Churn Analytics Dashboard**.

This dashboard analyzes customer behavior,
service usage and machine learning predictions
to understand why customers leave the company.
"""
    )

    st.markdown("---")

    # KPI Cards

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric(
        "Total Customers",
        f"{total_customers:,}"
    )

    c2.metric(
        "Active Customers",
        f"{active_customers:,}"
    )

    c3.metric(
        "Churn Customers",
        f"{churn_customers:,}"
    )

    c4.metric(
        "Churn Rate",
        f"{churn_rate:.2f}%"
    )

    c5.metric(
        "Avg Monthly Charges",
        f"${avg_monthly:.2f}"
    )

    st.markdown("---")

    left, right = st.columns([2,1])

    with left:

        st.subheader("📉 Customer Churn Distribution")

        st.image(
            os.path.join(BASE_DIR,
                         "images",
                         "churn_distribution.png"),
            use_container_width=True
        )

    with right:

        st.subheader("📋 Dataset Summary")

        st.write(f"**Rows :** {df.shape[0]}")
        st.write(f"**Columns :** {df.shape[1]}")
        st.write(f"**Average Tenure :** {avg_tenure:.1f} Months")
        st.write(f"**Average Monthly Charges :** ${avg_monthly:.2f}")

        st.success("Dataset Loaded Successfully ✅")

    st.markdown("---")

    st.subheader("🔍 Dataset Preview")

    st.dataframe(df.head(10), use_container_width=True)

    st.markdown("---")

    st.caption("Developed using Python • Streamlit • Logistic Regression • Matplotlib")
    # -------------------------------------------------------
# CUSTOMER ANALYSIS
# -------------------------------------------------------

elif menu == "👤 Customer Analysis":

    st.title("👤 Customer Analysis")

    st.markdown("""
This section analyzes customer demographics and behavior to understand
which customer groups are more likely to churn.
""")

    st.markdown("---")

    # ---------------- Gender ----------------

    st.subheader("🚻 Gender vs Customer Churn")

    st.image(
        os.path.join(BASE_DIR, "images", "gender_vs_churn.png"),
        use_container_width=True
    )

    st.info(
        """
**Insight**

• Male and Female customers show very similar churn rates.

• Gender is **not a significant factor** affecting customer churn.
"""
    )

    st.markdown("---")

    # ---------------- Tenure ----------------

    st.subheader("📅 Tenure vs Customer Churn")

    st.image(
        os.path.join(BASE_DIR, "images", "tenure_vs_churn.png"),
        use_container_width=True
    )

    st.info(
        """
**Insight**

• Customers with shorter tenure have a much higher probability of churning.

• Long-term customers are generally more loyal.
"""
    )

    st.markdown("---")

    # ---------------- Monthly Charges ----------------

    st.subheader("💰 Monthly Charges vs Customer Churn")

    st.image(
        os.path.join(BASE_DIR, "images", "monthly_charges.png"),
        use_container_width=True
    )

    st.info(
        """
**Insight**

• Customers paying higher monthly charges tend to churn more frequently.

• Higher pricing can contribute to customer attrition.
"""
    )

    st.markdown("---")

    # ---------------- Customer Summary ----------------

    st.subheader("📊 Customer Statistics")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Average Tenure",
        f"{df['tenure'].mean():.1f} Months"
    )

    c2.metric(
        "Average Monthly Charges",
        f"${df['MonthlyCharges'].mean():.2f}"
    )

    c3.metric(
        "Average Total Charges",
        f"${pd.to_numeric(df['TotalCharges'], errors='coerce').mean():.2f}"
    )

    st.markdown("---")

    st.success("Customer analysis completed successfully ✅")

    # -------------------------------------------------------
# SERVICE ANALYSIS
# -------------------------------------------------------

elif menu == "📦 Service Analysis":

    st.title("📦 Service Analysis")

    st.markdown("""
This section analyzes how different telecom services influence
customer churn and identifies the services most associated with churn.
""")

    st.markdown("---")

    # =======================
    # Internet Service
    # =======================

    st.subheader("🌐 Internet Service vs Customer Churn")

    st.image(
        os.path.join(BASE_DIR, "images", "internet_service.png"),
        use_container_width=True
    )

    st.info("""
**Business Insight**

• Fiber Optic customers have the highest churn.

• Customers without internet service show the lowest churn.

• Internet Service type is one of the strongest churn indicators.
""")

    st.markdown("---")

    # =======================
    # Contract Type
    # =======================

    st.subheader("📄 Contract Type vs Customer Churn")

    st.image(
        os.path.join(BASE_DIR, "images", "contract_vs_churn.png"),
        use_container_width=True
    )

    st.info("""
**Business Insight**

• Month-to-Month contracts have the highest churn.

• One-Year and Two-Year contracts significantly improve customer retention.

• Long-term contracts reduce churn risk.
""")

    st.markdown("---")

    # =======================
    # Payment Method
    # =======================

    st.subheader("💳 Payment Method vs Customer Churn")

    st.image(
        os.path.join(BASE_DIR, "images", "payment_method.png"),
        use_container_width=True
    )

    st.info("""
**Business Insight**

• Electronic Check customers tend to churn more.

• Automatic payment methods generally show lower churn rates.

• Encouraging Auto-Pay may help reduce churn.
""")

    st.markdown("---")

    # =======================
    # Tech Support
    # =======================

    st.subheader("🛠 Tech Support vs Customer Churn")

    st.image(
        os.path.join(BASE_DIR, "images", "tech_support.png"),
        use_container_width=True
    )

    st.info("""
**Business Insight**

• Customers without Tech Support churn significantly more.

• Providing technical support increases customer retention.

• Tech Support has a strong positive impact on customer loyalty.
""")

    st.markdown("---")

    # =======================
    # Service KPIs
    # =======================

    st.subheader("📊 Service Summary")

    c1, c2, c3 = st.columns(3)

    fiber = (df["InternetService"] == "Fiber optic").sum()
    month_contract = (df["Contract"] == "Month-to-month").sum()
    tech_support = (df["TechSupport"] == "Yes").sum()

    c1.metric(
        "Fiber Optic Users",
        f"{fiber:,}"
    )

    c2.metric(
        "Month-to-Month Contracts",
        f"{month_contract:,}"
    )

    c3.metric(
        "Customers with Tech Support",
        f"{tech_support:,}"
    )

    st.markdown("---")

    st.success("✅ Service analysis completed successfully.")

    # -------------------------------------------------------
# MODEL PERFORMANCE
# -------------------------------------------------------

elif menu == "🤖 Model Performance":

    st.title("🤖 Machine Learning Model Performance")

    st.markdown("""
This section evaluates the performance of the Logistic Regression model
used to predict customer churn.
""")

    st.markdown("---")

    # ================= Metrics =================

    st.subheader("📊 Model Evaluation Metrics")

    accuracy = 81.33
    precision = 68.09
    recall = 55.50
    f1 = 61.15
    roc_auc = 86.02

    m1, m2, m3, m4, m5 = st.columns(5)

    m1.metric("Accuracy", f"{accuracy:.2f}%")
    m2.metric("Precision", f"{precision:.2f}%")
    m3.metric("Recall", f"{recall:.2f}%")
    m4.metric("F1 Score", f"{f1:.2f}%")
    m5.metric("ROC-AUC", f"{roc_auc:.2f}%")

    st.markdown("---")
    # ================= Images =================

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("📊 Confusion Matrix")

        st.image(
            os.path.join(BASE_DIR,
                         "images",
                         "confusion_matrix.png"),
            use_container_width=True
        )

    with col2:

        st.subheader("📈 Feature Importance")

        st.image(
            os.path.join(BASE_DIR,
                         "images",
                         "feature_importance.png"),
            use_container_width=True
        )

    st.markdown("---")

    st.subheader("📈 ROC Curve")

    st.image(
    os.path.join(BASE_DIR, "images", "roc_curve.png"),
    use_container_width=True
)

        # -------------------------------------------------------
    # CORRELATION HEATMAP
    # -------------------------------------------------------

    st.markdown("---")

    st.subheader("🔥 Correlation Heatmap")

    st.image(
        os.path.join(BASE_DIR, "images", "correlation_heatmap.png"),
        use_container_width=True
    )
    
    st.subheader("📋 Classification Report")

    st.image(
        os.path.join(BASE_DIR, "images", "classification_report.png"),
        use_container_width=True
    )

    # ================= Business Insights =================

    st.subheader("💡 Model Insights")

    st.success("""
✔ Logistic Regression successfully classifies customer churn.

✔ Contract Type is one of the strongest predictors.

✔ Paperless Billing positively contributes towards churn.

✔ Customers with Tech Support are less likely to churn.

✔ Higher Monthly Charges increase churn probability.

✔ Longer Tenure customers generally remain loyal.

✔ Internet Service type significantly impacts churn behaviour.
""")

    st.markdown("---")

    st.info("""
### 📌 Business Recommendation

• Encourage customers to choose One-Year or Two-Year contracts.

• Promote Auto Payment methods.

• Improve Technical Support services.

• Provide retention offers to high-risk customers.

• Focus marketing efforts on Month-to-Month customers.

• Reduce churn by identifying customers with high monthly charges.
""")

    st.markdown("---")

    st.success("✅ Model evaluation completed successfully.")

# -------------------------------------------------------
# EXECUTIVE INSIGHTS
# -------------------------------------------------------

elif menu == "📈 Executive Insights":

    st.title("📈 Executive Business Insights")

    st.markdown("""
This page summarizes the most important findings from the Customer Churn Analysis
and provides actionable recommendations for business stakeholders.
""")

    st.markdown("---")

    # ===========================
    # Executive Summary
    # ===========================

    st.subheader("📊 Executive Summary")

    c1, c2 = st.columns(2)

    with c1:

        st.success("""
### Key Findings

✔ Overall Churn Rate is approximately 26%.

✔ Customers with Month-to-Month contracts have the highest churn.

✔ Customers with shorter tenure leave more frequently.

✔ Higher Monthly Charges increase churn probability.

✔ Internet Service strongly influences customer retention.
""")

    with c2:

        st.info("""
### Customer Behaviour

✔ Tech Support improves retention.

✔ Paperless Billing customers churn more.

✔ Electronic Check users show higher churn.

✔ Long-Term Contracts significantly reduce churn.

✔ Gender has minimal impact on churn.
""")

    st.markdown("---")

    # ===========================
    # Top Business Recommendations
    # ===========================

    st.subheader("🎯 Business Recommendations")

    st.warning("""
### Immediate Actions

1️⃣ Convert Month-to-Month customers into Long-Term Contracts.

2️⃣ Offer discounts to high-risk customers.

3️⃣ Improve Technical Support quality.

4️⃣ Promote Auto Payment methods.

5️⃣ Create loyalty rewards for long-tenure customers.

6️⃣ Identify customers with high monthly charges.

7️⃣ Target Fiber Optic customers with retention campaigns.

8️⃣ Improve onboarding for new customers.

9️⃣ Use predictive models to identify churn risk.

🔟 Launch personalized retention offers.
""")

    st.markdown("---")

    # ===========================
    # Overall Conclusion
    # ===========================

    st.subheader("📌 Project Conclusion")

    st.write("""
The Customer Churn Analysis project successfully identified several key
factors influencing customer attrition.

The Logistic Regression model demonstrated that customer contract type,
monthly charges, internet service, technical support, and tenure are among
the strongest predictors of churn.

By implementing targeted retention strategies based on these insights,
telecom companies can significantly improve customer satisfaction and reduce churn.
""")

    st.markdown("---")

    # ===========================
    # Skills Used
    # ===========================

    st.subheader("🛠 Technologies & Skills Used")

    skill1, skill2, skill3 = st.columns(3)

    with skill1:
        st.info("""
### Data Analysis
- Python
- Pandas
- NumPy
""")

    with skill2:
        st.info("""
### Visualization
- Matplotlib
- Streamlit
""")

    with skill3:
        st.info("""
### Machine Learning
- Scikit-Learn
- Logistic Regression
""")

    st.markdown("---")

    # ===========================
    # Project Highlights
    # ===========================

    st.subheader("🏆 Project Highlights")

    st.success("""
✅ End-to-End Customer Churn Analysis

✅ Data Cleaning & Preprocessing

✅ Exploratory Data Analysis (EDA)

✅ Business Insights

✅ Machine Learning Prediction

✅ Interactive Streamlit Dashboard

✅ Professional Data Visualization

✅ Executive-Level Reporting
""")

    st.markdown("---")

    st.caption("Developed by Sujal More | Customer Churn Analysis Dashboard | Python • Streamlit • Scikit-Learn")

st.markdown("""
<style>

/* =========================
   GLOBAL APP BACKGROUND
========================= */
[data-testid="stAppViewContainer"] {
    background: #f5f7fb;
    padding-top: 0rem;
}

/* =========================
   MAIN CONTAINER
========================= */
.block-container {
    padding-top: 3.2rem !important;
    padding-left: 2.5rem !important;
    padding-right: 2.5rem !important;
    max-width: 1450px;
}

/* =========================
   REMOVE DEFAULT HEADER GAP
========================= */
header[data-testid="stHeader"] {
    background: transparent;
}

/* =========================
   TYPOGRAPHY (PRO LOOK)
========================= */
h1 {
    font-size: 2.4rem !important;
    font-weight: 800 !important;
    color: #111827;
    margin-bottom: 0.4rem !important;
    letter-spacing: -0.5px;
}

h2 {
    font-size: 1.7rem !important;
    font-weight: 700 !important;
    color: #1f2937;
    margin-top: 1.2rem !important;
}

h3 {
    font-size: 1.2rem !important;
    font-weight: 600 !important;
    color: #374151;
}

/* =========================
   SIDEBAR (MODERN PANEL)
========================= */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #ffffff, #f9fafb);
    border-right: 1px solid #e5e7eb;
}

[data-testid="stSidebar"] * {
    font-size: 0.95rem;
}

/* =========================
   KPI / METRIC CARDS (IMPORTANT)
========================= */
[data-testid="metric-container"] {
    background: white;
    border-radius: 16px;
    padding: 18px;
    box-shadow: 0 6px 18px rgba(0,0,0,0.06);
    border: 1px solid #eef0f3;
    transition: all 0.2s ease-in-out;
}

[data-testid="metric-container"]:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 25px rgba(0,0,0,0.10);
}

/* Metric labels */
[data-testid="metric-container"] label {
    color: #6b7280 !important;
    font-size: 0.85rem !important;
}

/* Metric values */
[data-testid="metric-container"] div {
    font-size: 1.4rem !important;
    font-weight: 700 !important;
    color: #111827;
}

/* =========================
   IMAGE STYLING (CARDS)
========================= */
[data-testid="stImage"] {
    display: flex;
    justify-content: center;
    margin: 12px 0;
}

[data-testid="stImage"] img {
    width: 100% !important;
    max-height: 460px !important;
    object-fit: contain !important;
    border-radius: 16px;
    box-shadow: 0 10px 28px rgba(0,0,0,0.12);
    border: 1px solid #e5e7eb;
    background: white;
}

/* =========================
   BUTTONS (MODERN STYLE)
========================= */
.stButton > button {
    background: #2563eb;
    color: white;
    border-radius: 10px;
    padding: 0.5rem 1rem;
    font-weight: 600;
    border: none;
    transition: all 0.2s ease-in-out;
}

.stButton > button:hover {
    background: #1d4ed8;
    transform: translateY(-1px);
}

/* =========================
   DATAFRAMES (CLEAN TABLE)
========================= */
[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid #e5e7eb;
}

/* =========================
   SEPARATORS
========================= */
hr {
    margin: 1.2rem 0;
    border: none;
    border-top: 1px solid #e5e7eb;
}

/* =========================
   SCROLLBAR (OPTIONAL PRO TOUCH)
========================= */
::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-thumb {
    background: #cbd5e1;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: #94a3b8;
}

</style>
""", unsafe_allow_html=True)