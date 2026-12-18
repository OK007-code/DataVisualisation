import streamlit as st
import numpy as np
import pandas as pd

st.title('hi')
st.number_input('Enter a number')
st.text_input('Enter a text')
st.button('Click me')

df = pd.read_csv('sales_data.csv')

# 1. Dataset ki Shape (Rows aur Columns ka count)
st.subheader("Dataset Shape")
st.write(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

# 2. Pehli 5 rows (Head)
st.subheader("Dataset Head (Top 5 Rows)")
st.dataframe(df.head())

# 3. Columns ke naam
st.subheader("Column Names")
st.write(list(df.columns))

# 4. Pura Dataset
st.subheader("Full Dataset")
st.dataframe(df)
