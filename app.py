import streamlit as st
import pandas as pd
import numpy as np
from ydata_profiling import ProfileReport
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Exploratory Data Analysis (EDA) App",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(
    """
    <style>
        .main {
            background-color: #f0f2f6;
        }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    # 📊 Exploratory Data Analysis (EDA) App
    Upload a CSV file to generate automated EDA.
    """
)

st.sidebar.header("📂 Upload CSV File")
uploaded_file = st.sidebar.file_uploader("Choose a CSV file", type=["csv"])

@st.cache_data
def load_data(file):
    return pd.read_csv(file)

@st.cache_data
def generate_profile(df):
    return ProfileReport(df, explorative=True)

if uploaded_file is not None:
    df = load_data(uploaded_file)

    st.subheader("📄 Dataset Preview")
    st.dataframe(df.head(20))

    st.subheader("📈 Dataset Shape")
    st.write(f"Rows: {df.shape[0]} | Columns: {df.shape[1]}")

    st.subheader("📊 Summary Statistics")
    st.write(df.describe())

    st.subheader("🧠 Profiling Report")
    profile = generate_profile(df)
    components.html(profile.to_html(), height=1000, scrolling=True)

else:
    st.info("👈 Upload a CSV file from the sidebar to begin EDA")

    if st.sidebar.button("Use Example Dataset"):
        df = pd.DataFrame(
            np.random.randn(100, 5),
            columns=["Feature A", "Feature B", "Feature C", "Feature D", "Feature E"]
        )

        st.subheader("📄 Example Dataset Preview")
        st.dataframe(df.head(20))

        st.subheader("🧠 Profiling Report")
        profile = generate_profile(df)
        components.html(profile.to_html(), height=1000, scrolling=True)

