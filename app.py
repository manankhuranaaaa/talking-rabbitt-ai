import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Talking Rabbitt - AI Analytics")

uploaded_file = st.file_uploader("Upload your CSV file")

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.write("Data Preview")
    st.dataframe(df)

    question = st.text_input("Ask a question about your data")

    if question:
        if "highest revenue" in question.lower():
            max_row = df.loc[df['Revenue'].idxmax()]
            st.write(f"Highest revenue region: {max_row['Region']} - {max_row['Revenue']}")

            fig, ax = plt.subplots()
            ax.bar(df['Region'], df['Revenue'])
            st.pyplot(fig)