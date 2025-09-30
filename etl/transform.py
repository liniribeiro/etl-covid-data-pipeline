import pandas as pd

def clean_country_names(df):
    # clean country names
    exclude_words = ("world", "england", "wales", "europe", "european","upper",
                     "high", "low", "lower", "summer", "asia", "winter", "south", "north", "america", "australia")
    df = df[~df['country'].str.lower().str.contains('|'.join(exclude_words))]

    return df

def transform_dates(df):
    # Make a copy to avoid modifying original df
    df = df.copy()

    # Convert 'date' column to datetime, coerce errors to NaT
    df['date'] = pd.to_datetime(df['date'], errors='coerce')

    # Drop rows where 'date' could not be converted
    df = df.dropna(subset=['date'])

    print(df['date'].dtype)
    print(df['date'].head())
    print(df['date'].isna().sum())

    return df

def aggregate_monthly(df):
    df = df.copy()
    print(df['date'].dtype)
    df['month'] = df['date'].dt.to_period('M')
    df_monthly = (
        df.groupby(['country', 'month']).agg({
            'new_cases'         : 'sum',
            'new_deaths'        : 'sum',
            'total_cases'       : 'max',
            'total_deaths'      : 'max',
            'total_vaccinations': 'max',
            'total_boosters'    : 'max'
        }).reset_index()
    )
    df_monthly['month'] = df_monthly['month'].astype(str)
    return df_monthly

def filter_by_date(df):
    df_filtered = df.copy()

    df_filtered['date'] = pd.to_datetime(df_filtered['date'], errors='coerce')


    today = pd.Timestamp.today().normalize()

    df_filtered = df_filtered[df_filtered['date'] <= today]

    print("Future rows removed:", (df['date'] > today).sum())
    return df_filtered

def transform_data(df):
    """Perform basic data cleaning."""

    columns = ['date', 'country', 'total_cases', 'new_cases', 'total_deaths', 'new_deaths', 'total_vaccinations',
               'total_boosters']
    df = df[columns]

    df = transform_dates(df)
    df = filter_by_date(df)

    # Define columns for each type of fill operation
    fillna_cols = ['new_cases', 'new_deaths']
    ffill_cols = ['total_cases', 'total_deaths', 'total_vaccinations', 'total_boosters']

    # Apply the transformations
    df.loc[:, fillna_cols] = df[fillna_cols].fillna(0)
    df.loc[:, ffill_cols] = df[ffill_cols].ffill().bfill()  # fowardfill and Backfill to handle leading NaNs

    df = clean_country_names(df)

    df.to_csv("../data/processed/covid_daily.csv", index=False)

    df_monthly = aggregate_monthly(df)
    df_monthly.to_csv("../data/processed/covid_monthly.csv", index=False)


    df_latest_snapshot = (
        df.sort_values("date")
        .groupby("country")
        .tail(1)
    )
    df.to_csv("../data/processed/latest_snapshot.csv", index=False)

    return df, df_monthly, df_latest_snapshot