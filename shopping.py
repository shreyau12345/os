import streamlit as st
import pandas as pd

st.title("Online Shopping Purchase Analysis")

# Upload CSV
uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is not None:
    
    # Read dataset
    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df)

    # Encode Gender
    if "Gender" in df.columns:
        df["Gender"] = df["Gender"].map({"Male": 1, "Female": 0})

    st.subheader("Dataset After Encoding Gender")
    st.dataframe(df.head())

    # Summary statistics
    st.subheader("Summary Statistics")
    st.write(df.describe())

    # Purchase Distribution
    st.subheader("Purchase Distribution")
    purchase_counts = df["Purchased"].value_counts()
    st.bar_chart(purchase_counts)

    # Time spent vs Purchase
    st.subheader("Time Spent vs Purchase")
    st.scatter_chart(df[["Time_Spent_Minutes", "Pages_Viewed"]])

import streamlit as st
import pandas as pd

# Function to set background
def set_bg():
    st.markdown(
        """
        <style>
        .stApp {
            background-image: url("https://images.unsplash.com/photo-1551288049-bebda4e38f71");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

set_bg()

st.title("Online Shopping Purchase Analysis")    