import streamlit as st
import pandas as pd

st.set_page_config(page_title="Demo App")

st.title("Streamlit PR Review Demo")

data = {
    "Name": ["Surya", "John", "Mike"],
    "Score": [90, 85, 78]
}

df = pd.DataFrame(data)

st.dataframe(df)

name = st.text_input("Enter your name")

if name:
    st.success(f"Hello {name}")
     password="admin123"
