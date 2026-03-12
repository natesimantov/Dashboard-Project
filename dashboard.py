import streamlit as st

st.set_page_config(page_title="Simple Dashboard", layout="wide")
st.title("📊 Nate's First Dashboard")

# Sidebar
st.sidebar.header("Dashboard Controls")
option = st.sidebar.selectbox(
    'Select data to display:',
    ('Option 1', 'Option 2', 'Option 3')
)

st.write(f"You selected: {option}")

# Columns for KPIs
col1, col2, col3 = st.columns(3)
col1.metric("Revenue", "$12,000", "+5%")
col2.metric("Users", "1,250", "+3%")
col3.metric("Bounce Rate", "38%", "-1%")

# Sample chart
import pandas as pd
import numpy as np

chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=["A", "B", "C"]
)

st.line_chart(chart_data)
