import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Failure Injected ETL Dashboard", layout="wide")

st.title("Failure Injected Data Integration Pipeline")

# --------------------------
# Benchmark
# --------------------------

st.header("Benchmark Report")

if os.path.exists("reports/benchmark_report.csv"):
    benchmark = pd.read_csv("reports/benchmark_report.csv")
    st.dataframe(benchmark)
else:
    st.warning("Benchmark report not found.")

# --------------------------
# Data Lineage
# --------------------------

st.header("Data Lineage")

if os.path.exists("lineage/data_lineage.csv"):
    lineage = pd.read_csv("lineage/data_lineage.csv")
    st.dataframe(lineage)
else:
    st.warning("No lineage data found.")

# --------------------------
# Pipeline Log
# --------------------------

st.header("Pipeline Log")

if os.path.exists("logs/pipeline.log"):
    with open("logs/pipeline.log", "r") as f:
        st.text(f.read())
else:
    st.warning("Log file not found.")