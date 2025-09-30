import os

import pandas as pd

COVID_DATASET_URL = "https://catalog.ourworldindata.org/garden/covid/latest/compact/compact.csv"
COVID_DATASET_LOCAL_PATH = "../data/raw/covid_data.csv"

def extract_data():
    """Load covid dataset, if not present locally, download it."""
    if os.path.exists(COVID_DATASET_LOCAL_PATH):
        df = pd.read_csv(COVID_DATASET_LOCAL_PATH)
    else:
        # If the file does not exist locally, download it
        df = pd.read_csv(COVID_DATASET_URL)
        df.to_csv(COVID_DATASET_LOCAL_PATH, index=False)
    return df
