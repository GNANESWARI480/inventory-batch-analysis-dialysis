#importing required libraries
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#loading the final dataset
df = pd.read_csv("data/final_inventory_data.csv")


#dashboard title and description
st.title("Inventory & Batch Analysis – Dialysis Manufacturing")
st.write("This dashboard provides insights into production trends, batch quality, and inventory risks.")


#show dataset preview
st.subheader("Dataset Preview")
st.dataframe(df.head())


#product type filter
product = st.selectbox(
    "Select Product Type",
    options=df['Product_Type'].unique()
)

filtered_df = df[df['Product_Type'] == product]


#production trend chart
st.subheader("Production Trend")

plt.figure()
sns.lineplot(
    x='Date',
    y='Production_Quantity',
    data=filtered_df,
    marker='o'
)
plt.xticks(rotation=45)
plt.title("Production Over Time")
st.pyplot(plt)


#inventory status distribution
st.subheader("Inventory Status Distribution")

plt.figure()
sns.countplot(x='Inventory_Status', data=filtered_df)
plt.title("Inventory Risk Levels")
st.pyplot(plt)


#Low & critical stock alerts
st.subheader("Inventory Alerts")

alerts = filtered_df[filtered_df['Inventory_Status'] != 'Normal']

if alerts.empty:
    st.success("No low or critical inventory issues.")
else:
    st.warning("Attention required for the following batches:")
    st.dataframe(alerts[['Batch_ID', 'Inventory_Level', 'Inventory_Status']])
