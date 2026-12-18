
import streamlit as st
import pandas as pd
from matcher import find_duplicates

st.set_page_config(
    page_title="Duplicate Listing Finder",
    page_icon="🔎",
    layout="wide"
)

st.title("Duplicate Listing Finder")
st.write("Find and group listings belonging to the same product.")

st.divider()

uploaded_file = st.file_uploader(
    "Upload product listings CSV",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        st.subheader("Dataset")
        st.write("Total listings:", len(df))
        st.dataframe(df.head(10), use_container_width=True)

        columns = df.columns.tolist()

        if not columns:
            st.error("The uploaded CSV has no columns.")

        else:
            suggested = next(
                (c for c in columns if c.lower() in
                 ["title", "product_title", "name", "listing_title"]),
                columns[0]
            )

            title_column = st.selectbox(
                "Select product title column",
                columns,
                index=columns.index(suggested)
            )

            threshold = st.slider(
                "Matching threshold",
                min_value=80,
                max_value=100,
                value=90
            )

            if st.button("Find Duplicate Products"):

                with st.spinner("Comparing product listings..."):

                    result, summary = find_duplicates(
                        df,
                        title_column,
                        threshold
                    )

                    st.session_state["result"] = result
                    st.session_state["summary"] = summary

            if "result" in st.session_state:

                result = st.session_state["result"]
                summary = st.session_state["summary"]

                st.divider()
                st.subheader("Matching Results")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Total Listings",
                    summary["total_listings"]
                )

                col2.metric(
                    "Distinct Products",
                    summary["distinct_products"]
                )

                col3.metric(
                    "Duplicate Groups",
                    summary["duplicate_groups"]
                )

                st.metric(
                    "Average Matching Confidence",
                    f'{summary["average_confidence"]}%'
                )

                st.subheader("Product Groups")

                st.dataframe(
                    result,
                    use_container_width=True
                )

                st.download_button(
                    "Download Final Report",
                    result.to_csv(index=False),
                    "duplicate_report.csv",
                    "text/csv"
                )

    except Exception as error:
        st.error(f"Error: {error}")

else:
    st.info("Upload your 500 product listings CSV to begin.")
