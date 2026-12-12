"""Streamlit interface for DataLens."""

from __future__ import annotations

import io

import pandas as pd
import streamlit as st

from datalens import analyze_dataframe, remove_duplicates

st.set_page_config(page_title="DataLens", page_icon="🔎", layout="wide")
st.title("🔎 DataLens")
st.caption("A simple, open-source workspace for understanding and cleaning tabular data.")

uploaded_file = st.file_uploader("Upload a CSV or Excel file", type=["csv", "xlsx", "xls"])

if uploaded_file is None:
    st.info("Upload a CSV or Excel file to begin. Your file is processed in this app session.")
    st.markdown("**What DataLens checks**")
    st.markdown("- Missing values in each column\n- Duplicate rows\n- Column data types and unique values\n- Summary statistics for numeric columns")
    st.stop()

try:
    if uploaded_file.name.lower().endswith(".csv"):
        dataframe = pd.read_csv(uploaded_file)
    else:
        dataframe = pd.read_excel(uploaded_file)
except Exception as error:
    st.error(f"Could not read this file: {error}")
    st.stop()

report = analyze_dataframe(dataframe)
st.subheader("Data overview")
first, second, third, fourth = st.columns(4)
first.metric("Rows", f"{report['rows']:,}")
second.metric("Columns", f"{report['columns']:,}")
third.metric("Duplicate rows", f"{report['duplicate_rows']:,}")
fourth.metric("Missing cells", f"{report['missing_cells']:,}", f"{report['missing_percent']}%")

st.subheader("Preview")
st.dataframe(dataframe.head(100), use_container_width=True)

st.subheader("Column quality")
st.dataframe(pd.DataFrame(report["column_details"]), use_container_width=True)

if report["numeric_summary"]:
    st.subheader("Numeric summary")
    summary = pd.DataFrame(report["numeric_summary"])
    st.dataframe(summary, use_container_width=True)

st.subheader("Clean your data")
cleaned = remove_duplicates(dataframe)
removed = len(dataframe) - len(cleaned)
st.write(f"Removing duplicate rows will remove **{removed:,}** row(s).")
csv_bytes = cleaned.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download cleaned CSV",
    data=csv_bytes,
    file_name="datalens_cleaned.csv",
    mime="text/csv",
    disabled=removed == 0,
)
