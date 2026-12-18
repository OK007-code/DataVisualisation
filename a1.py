import streamlit as st
import numpy as np
import pandas as pd
st.title(' hi ')
st.number_input('Enter a number')
st.text_input('Enter a text')
st.button('Click me')
pd.set_option('display.max_rows', 500)
pd.set_option('display.max_columns', 500)
pd.set_option('display.width', 1000)
pd.set_option('display.max_colwidth', 500)
