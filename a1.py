import streamlit as st
import numpy as np
import pandas as pd

st.title('Sales Data Explorer')

# Data load karein
df = pd.read_csv('sales_data.csv')

# Selectbox options
option = st.selectbox(
    'Select to view the dataset and its properties',
    (
        'Full Dataset',
        'Head (Top 5 Rows)',
        'Tail (Bottom 5 Rows)',
        'Shape',
        'Column Names',
        'Describe (Summary Stats)',
        'Null Values'
    )
)

# Selection ke hisaab se output dikhana
if option == 'Full Dataset':
    st.subheader('Full Dataset')
    st.dataframe(df)

elif option == 'Head (Top 5 Rows)':
    st.subheader('Top 5 Rows (Head)')
    st.dataframe(df.head())

elif option == 'Tail (Bottom 5 Rows)':
    st.subheader('Bottom 5 Rows (Tail)')
    st.dataframe(df.tail())

elif option == 'Shape':
    st.subheader('Dataset Shape')
    st.write(f"Total Rows: **{df.shape[0]}**")
    st.write(f"Total Columns: **{df.shape[1]}**")

elif option == 'Column Names':
    st.subheader('Column Names')
    st.write(list(df.columns))

elif option == 'Describe (Summary Stats)':
    st.subheader('Statistical Summary (Describe)')
    st.dataframe(df.describe())

elif option == 'Null Values':
    st.subheader('Null Values Count')
    null_df = df.isnull().sum().reset_index()
    null_df.columns = ['Column Name', 'Missing Values']
    st.dataframe(null_df)
