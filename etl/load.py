from sqlalchemy import create_engine

def load_data(df_daily, df_monthly, df_latest_snapshot):
    engine = create_engine("sqlite:///../data/covid.db")
    df_daily.to_sql("covid_daily", engine, if_exists="replace", index=False)


    df_monthly.to_sql("covid_monthly", engine, if_exists="replace", index=False)
    df_latest_snapshot.to_sql("covid_latest_snapshot", engine, if_exists="replace", index=False)

    print("Data loaded successfully into the database")