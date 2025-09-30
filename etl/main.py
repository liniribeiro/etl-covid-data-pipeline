from etl.extract import extract_data
from etl.load import load_data
from etl.transform import transform_data


def run_etl():
    raw_df = extract_data()
    df_daily, df_monthly, df_latest_snapshot = transform_data(raw_df)
    load_data(df_daily, df_monthly, df_latest_snapshot)

if __name__ == "__main__":
    run_etl()
