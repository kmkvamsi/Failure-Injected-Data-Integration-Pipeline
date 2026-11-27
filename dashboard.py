import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Failure Injected ETL Dashboard",
    layout="wide"
)

st.title("Failure Injected Data Integration Pipeline Dashboard")

# ---------------- Benchmark ----------------
st.header("📊 Benchmark Report")

if os.path.exists("reports/benchmark_report.csv"):
    benchmark = pd.read_csv("reports/benchmark_report.csv")
    st.dataframe(benchmark)
else:
    st.warning("Benchmark report not found.")

# ---------------- Lineage ----------------
st.header("📌 Data Lineage")

if os.path.exists("lineage/data_lineage.csv"):
    lineage = pd.read_csv("lineage/data_lineage.csv")
    st.dataframe(lineage)
else:
    st.warning("Data Lineage not found.")

# ---------------- Logs ----------------
st.header("📄 Pipeline Logs")

if os.path.exists("logs/pipeline.log"):
    with open("logs/pipeline.log", "r") as file:
        st.text(file.read())
else:
    st.warning("Pipeline log not found.")