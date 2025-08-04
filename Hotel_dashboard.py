import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("hotels.csv")

# --- SIDEBAR ---
st.sidebar.image("images.jpeg", use_column_width=True)
st.sidebar.title("Hotel Booking Dashboard")

# --- KPIs ---
st.title("Key Performance Indicators")

total_bookings = len(df)
cancel_rate = df['is_canceled'].mean() * 100
avg_lead_time = df['lead_time'].mean()
avg_adr = df['adr'].mean()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Bookings", f"{total_bookings:,}")
col2.metric("Cancellation Rate", f"{cancel_rate:.1f} %")
col3.metric("Avg. Lead Time", f"{avg_lead_time:.0f} days")
col4.metric("Avg. ADR", f"${avg_adr:.2f}")

# --- Visualization ---
st.title("Average Daily Rate by Month")

month_order = ['January', 'February', 'March', 'April', 'May', 'June', 
               'July', 'August', 'September', 'October', 'November', 'December']
df['arrival_date_month'] = pd.Categorical(df['arrival_date_month'], categories=month_order, ordered=True)

monthly_avg_adr = df.groupby('arrival_date_month')['adr'].mean().reindex(month_order)

fig, ax = plt.subplots()
monthly_avg_adr.plot(kind='bar', ax=ax, color='skyblue')
ax.set_ylabel("Average ADR ($)")
ax.set_xlabel("Month")
ax.set_title("Average Daily Rate by Month")
st.pyplot(fig)