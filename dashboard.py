
import streamlit as st
import pandas as pd
import numpy as np

# ------------------------------------------------
# 1. PAGE CONFIGURATION
# ------------------------------------------------

st.set_page_config(
    page_title="Data Analysis Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Interactive Data Analysis Dashboard")
st.write("Upload your CSV file and explore your dataset.")
st.divider()


# ------------------------------------------------
# 2. SIDEBAR
# ------------------------------------------------

st.sidebar.title("Dashboard Navigation")

page = st.sidebar.radio(
    "Choose a page:",
    ["Home", "Data Explorer", "Statistics", "Visualization"]
)


# ------------------------------------------------
# 3. FILE UPLOADER
# ------------------------------------------------

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV File",
    type=["csv"]
)


# ------------------------------------------------
# 4. LOAD DATA WITH CACHING
# ------------------------------------------------

@st.cache_data
def load_data(file):
    return pd.read_csv(file)


if uploaded_file is None:

    st.info("Please upload a CSV file from the sidebar.")

    # Sample dataset
    df = pd.DataFrame({
        "Name": ["Amit", "Rahul", "Priya", "Sneha", "John"],
        "Age": [22, 25, 21, 24, 23],
        "Department": ["IT", "HR", "IT", "Sales", "HR"],
        "Salary": [30000, 40000, 35000, 45000, 38000]
    })

    st.warning("Currently displaying sample data.")

else:
    df = load_data(uploaded_file)


# ------------------------------------------------
# 5. HOME PAGE
# ------------------------------------------------

if page == "Home":

    st.header("Dataset Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Rows", df.shape[0])

    with col2:
        st.metric("Total Columns", df.shape[1])

    with col3:
        st.metric("Missing Values", int(df.isnull().sum().sum()))

    with col4:
        st.metric("Duplicate Rows", int(df.duplicated().sum()))

    st.subheader("Dataset Preview")

    st.dataframe(df.head(10), use_container_width=True)

    with st.expander("View Dataset Information"):
        st.write("Column Names:", df.columns.tolist())
        st.write("Data Types:")
        st.write(df.dtypes.astype(str))
        st.write("Missing Values:")
        st.write(df.isnull().sum())


# ------------------------------------------------
# 6. DATA EXPLORER
# ------------------------------------------------

elif page == "Data Explorer":

    st.header("Explore Your Dataset")

    st.subheader("Complete Dataset")

    st.dataframe(df, use_container_width=True)

    st.subheader("Column Selection")

    selected_columns = st.multiselect(
        "Select columns:",
        options=df.columns.tolist(),
        default=df.columns.tolist()
    )

    if selected_columns:
        st.dataframe(df[selected_columns], use_container_width=True)

    st.subheader("Filter Data")

    filter_column = st.selectbox(
        "Select a column to filter:",
        options=df.columns.tolist()
    )

    unique_values = df[filter_column].dropna().unique()

    selected_values = st.multiselect(
        "Select values:",
        options=unique_values.tolist(),
        default=unique_values.tolist()
    )

    filtered_df = df[df[filter_column].isin(selected_values)]

    st.write("Filtered Dataset")
    st.dataframe(filtered_df, use_container_width=True)

    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Filtered CSV",
        data=csv,
        file_name="filtered_data.csv",
        mime="text/csv"
    )


# ------------------------------------------------
# 7. STATISTICS PAGE
# ------------------------------------------------

elif page == "Statistics":

    st.header("Statistical Analysis")

    st.subheader("Descriptive Statistics")

    st.dataframe(df.describe(include="all"), use_container_width=True)

    st.subheader("Missing Values Analysis")

    missing = df.isnull().sum()

    st.dataframe(
        missing.reset_index().rename(
            columns={"index": "Column", 0: "Missing Values"}
        ),
        use_container_width=True
    )

    st.subheader("Duplicate Analysis")

    st.write("Total Duplicate Rows:", df.duplicated().sum())

    st.subheader("Numeric Column Analysis")

    numeric_columns = df.select_dtypes(include=np.number).columns.tolist()

    if numeric_columns:

        selected_numeric = st.selectbox(
            "Choose numeric column:",
            numeric_columns
        )

        st.write("Mean:", df[selected_numeric].mean())
        st.write("Median:", df[selected_numeric].median())
        st.write("Maximum:", df[selected_numeric].max())
        st.write("Minimum:", df[selected_numeric].min())

    else:
        st.info("No numeric columns available.")


# ------------------------------------------------
# 8. VISUALIZATION PAGE
# ------------------------------------------------

elif page == "Visualization":

    st.header("Data Visualization")

    numeric_columns = df.select_dtypes(include=np.number).columns.tolist()

    if numeric_columns:

        chart_type = st.selectbox(
            "Select Chart Type:",
            ["Histogram", "Bar Chart", "Line Chart"]
        )

        selected_column = st.selectbox(
            "Select Numeric Column:",
            numeric_columns
        )

        if chart_type == "Histogram":

            st.subheader("Histogram")

            st.bar_chart(
                df[selected_column].value_counts().sort_index()
            )

        elif chart_type == "Bar Chart":

            st.subheader("Bar Chart")

            category_columns = df.select_dtypes(
                exclude=np.number
            ).columns.tolist()

            if category_columns:

                category = st.selectbox(
                    "Select Category:",
                    category_columns
                )

                chart_data = df.groupby(category)[selected_column].mean()

                st.bar_chart(chart_data)

            else:
                st.info("No categorical columns available.")

        elif chart_type == "Line Chart":

            st.subheader("Line Chart")

            st.line_chart(df[selected_column])

    else:
        st.warning("No numeric columns available for visualization.")


# ------------------------------------------------
# 9. FOOTER
# ------------------------------------------------

st.divider()

st.caption("Created using Python, Pandas and Streamlit.")
