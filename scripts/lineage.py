import pandas as pd
import os
from datetime import datetime

os.makedirs("lineage", exist_ok=True)

def write_lineage(source_file, target_table, rows_loaded, status):

    lineage_file = "lineage/data_lineage.csv"

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    data = {
        "Timestamp": [current_time],
        "Source File": [source_file],
        "Target Table": [target_table],
        "Rows Loaded": [rows_loaded],
        "Status": [status]
    }

    df = pd.DataFrame(data)

    if os.path.exists(lineage_file):
        df.to_csv(lineage_file, mode="a", header=False, index=False)
    else:
        df.to_csv(lineage_file, index=False)