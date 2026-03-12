import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Smart CSV Analyzer")

st.write("Upload a CSV file to analyze your dataset")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.success("File uploaded successfully!")

    # Dataset preview
    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    # Dataset info
    st.subheader("Dataset Shape")
    st.write("Rows:", df.shape[0])
    st.write("Columns:", df.shape[1])

    # Statistics
    st.subheader("Statistical Summary")
    st.write(df.describe())

    # Missing values
    st.subheader("Missing Values")
    missing_values = df.isnull().sum()
    st.write(missing_values)

    # Correlation matrix
    st.subheader("Correlation Matrix")
    correlation = df.corr(numeric_only=True)
    st.write(correlation)

    # Visualization
    st.subheader("Data Visualization")

    numeric_columns = df.select_dtypes(include=['float64', 'int64']).columns

    if len(numeric_columns) > 0:

        column = st.selectbox("Select Column", numeric_columns)

        fig, ax = plt.subplots()

        ax.hist(df[column].dropna())

        ax.set_xlabel(column)
        ax.set_ylabel("Frequency")

        st.pyplot(fig)

    else:
        st.write("No numeric columns available for visualization.")