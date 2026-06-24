from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Tourism Dashboard", layout="wide")

st.title("Tourism Dashboard")

# Find the dataset in the current folder.
data_file = Path("colab_tourism_practice_300 (3).csv")
if not data_file.exists():
    candidates = list(Path().glob("colab_tourism_practice_300*.csv"))
    if candidates:
        data_file = candidates[0]
    else:
        st.error("Dataset CSV not found. Place the CSV file in the project folder.")
        st.stop()

# Load Dataset
df = pd.read_csv(data_file)

# Metrics
rows = df.shape[0]
columns = df.shape[1]
total_revenue = df["Revenue_INR_Thousands"].sum()
avg_revenue = df["Revenue_INR_Thousands"].mean()
avg_satisfaction = df["Satisfaction_Score"].mean()
top_region = df["Region"].mode()[0]
top_purpose = df["Purpose_of_Visit"].mode()[0]
top_month = df["Month"].mode()[0]

dashboard_style = """
<style>
.dashboard-shell {
    background: linear-gradient(135deg, #0b1222 0%, #11214a 100%);
    color: #e2e8f0;
    padding: 24px;
    border-radius: 18px;
    margin-bottom: 24px;
    box-shadow: 0 30px 80px rgba(0, 0, 0, 0.35);
}
.dashboard-header {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    gap: 18px;
    align-items: flex-start;
    margin-bottom: 24px;
}
.dashboard-header h1 {
    margin: 0;
    font-size: 2.4rem;
    letter-spacing: -0.03em;
}
.dashboard-header p {
    margin: 8px 0 0;
    color: #cbd5e1;
    max-width: 56rem;
}
.dashboard-badge {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(148, 163, 184, 0.18);
    padding: 14px 20px;
    border-radius: 14px;
    color: #f8fafc;
    min-width: 180px;
    text-align: center;
}
.metric-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 18px;
}
.metric-card {
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(148, 163, 184, 0.16);
    padding: 20px;
    border-radius: 16px;
    min-height: 130px;
}
.metric-card h2 {
    margin: 0 0 8px;
    font-size: 2rem;
    color: #f8fafc;
}
.metric-card p {
    margin: 0;
    color: #cbd5e1;
}
.insight-row {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 18px;
    margin-top: 18px;
}
.insight-card {
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(148, 163, 184, 0.14);
    border-radius: 16px;
    padding: 18px;
}
.insight-card h3 {
    margin-top: 0;
    font-size: 1rem;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}
.insight-card p {
    margin: 12px 0 0;
    color: #f8fafc;
    font-size: 1.45rem;
    line-height: 1.2;
}
</style>
"""

dashboard_html = f"""
<div class=\"dashboard-shell\">
  <div class=\"dashboard-header\">
    <div>
      <h1>Tourism Analytics Dashboard</h1>
      <p>Explore the tourism dataset with revenue, satisfaction, and travel insights presented in a sleek HTML/CSS layout.</p>
    </div>
    <div class=\"dashboard-badge\">
      <strong>{rows} bookings</strong><br />Total records
    </div>
  </div>
  <div class=\"metric-grid\">
    <div class=\"metric-card\">
      <h2>{rows}</h2>
      <p>Total Bookings</p>
    </div>
    <div class=\"metric-card\">
      <h2>₹{total_revenue:,.1f}K</h2>
      <p>Total Revenue</p>
    </div>
    <div class=\"metric-card\">
      <h2>{avg_revenue:,.2f}K</h2>
      <p>Average Revenue</p>
    </div>
    <div class=\"metric-card\">
      <h2>{avg_satisfaction:.2f}</h2>
      <p>Average Satisfaction</p>
    </div>
  </div>
  <div class=\"insight-row\">
     <div class=\"insight-card\">
       <h3>Top Region</h3>
       <p>{top_region}</p>
     </div>
     <div class=\"insight-card\">
       <h3>Top Purpose</h3>
       <p>{top_purpose}</p>
     </div>
     <div class=\"insight-card\">
       <h3>Top Month</h3>
       <p>{top_month}</p>
     </div>
  </div>
</div>
"""

st.markdown(dashboard_style + dashboard_html, unsafe_allow_html=True)

st.subheader("Dataset Preview")
st.dataframe(df.head(10))

# Dataset Info
col1, col2 = st.columns(2)
with col1:
    st.metric("Rows", rows)
    st.metric("Columns", columns)
with col2:
    st.metric("Top Region", top_region)
    st.metric("Top Purpose", top_purpose)

numeric_cols = df.select_dtypes(include="number").columns
column = st.selectbox("Select numeric column for charts", numeric_cols)

fig1 = px.histogram(df, x=column, title=f"Histogram of {column}")
fig2 = px.box(df, y=column, title=f"Box plot of {column}")

st.plotly_chart(fig1, use_container_width=True)
st.plotly_chart(fig2, use_container_width=True)

corr = df[numeric_cols].corr()
st.subheader("Correlation Matrix")
st.dataframe(corr)

st.subheader("Summary Statistics")
st.write(df.describe())

st.success("Dashboard created successfully.")