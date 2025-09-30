import pandas as pd

from etl.transform import clean_country_names, transform_dates, filter_by_date


def test_clean_country_names():
    # Arrange
    data = {
        "country": [
            "World",               # should be removed
            "European Union (27)", # should be removed
            "North America",       # should be removed
            "South Korea",         # should be removed (contains 'south')
            "Brazil",              # should stay
            "Japan",               # should stay
            "USA",                 # should stay
        ],
        "total_cases": [1, 2, 3, 4, 5, 6, 7],
    }
    df = pd.DataFrame(data)

    # Act
    cleaned_df = clean_country_names(df)

    # Assert
    assert "World" not in cleaned_df["country"].values
    assert "European Union (27)" not in cleaned_df["country"].values
    assert "North America" not in cleaned_df["country"].values
    assert "South Korea" not in cleaned_df["country"].values
    assert "Brazil" in cleaned_df["country"].values
    assert "Japan" in cleaned_df["country"].values
    assert "USA" in cleaned_df["country"].values
    # Ensure row count matches expectations
    assert len(cleaned_df) == 3


def test_process_dates():
    # Arrange: create a test dataframe
    data = {
        "date"   : ["2021-01-01", "2021-01-15", "invalid_date", None, "2021-03-20"],
        "country": ["USA", "USA", "USA", "Brazil", "Brazil"]
    }
    df = pd.DataFrame(data)

    # Act: run the function
    cleaned_df = transform_dates(df)

    # Assert: check the 'date' column is datetime
    assert pd.api.types.is_datetime64_any_dtype(cleaned_df['date']), "Date column is not datetime"

    # Assert: no nulls remain in 'date'
    assert cleaned_df['date'].isna().sum() == 0, "There are nulls in date column"

    # Assert: month column exists and is a Period
    assert 'month' in cleaned_df.columns, "Month column was not created"
    assert isinstance(cleaned_df['month'][0], pd.Period), "Month column is not a Period"

    # Assert: correct rows are kept (invalid/None removed)
    assert len(cleaned_df) == 3, "Unexpected number of rows after cleaning"

    # Optional: check month values
    expected_months = pd.PeriodIndex(['2021-01', '2021-01', '2021-03'], freq='M')
    assert all(cleaned_df['month'] == expected_months), "Month values are incorrect"

def test_filter_by_date_removes_future_rows():
    today = pd.Timestamp.today().normalize()

    # Build a dataframe with past, today, and future dates
    df = pd.DataFrame({
        "date": [
            today - pd.Timedelta(days=1),  # past
            today,                         # today
            today + pd.Timedelta(days=30)  # future
        ],
        "value": [10, 20, 30]
    })

    df_filtered = filter_by_date(df)

    # Check that no dates in the result are greater than today
    assert (df_filtered['date'] > today).sum() == 0

    # Check that past and today rows are still present
    assert today in df_filtered['date'].values
    assert (today - pd.Timedelta(days=1)) in df_filtered['date'].values

    # Check that future row is removed
    assert (today + pd.Timedelta(days=30)) not in df_filtered['date'].values