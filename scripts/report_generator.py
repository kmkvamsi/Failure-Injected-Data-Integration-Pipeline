import pandas as pd
import os
from datetime import datetime

os.makedirs("reports", exist_ok=True)

def generate_error_report(errors):

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    filename = f"reports/error_report_{timestamp}.csv"

    df = pd.DataFrame({
        "Error": errors
    })

    df.to_csv(filename, index=False)

    return filename