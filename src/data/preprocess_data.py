import pandas as pd

def preprocess_data(df: pd.DataFrame):
    # Converting Date to datetime format
    df["Date"] = pd.to_datetime(df["Date"], dayfirst=True, format="mixed")

    holiday_dates = [
    "2-Feb-10", "11-Feb-11", '10-Feb-12', "8-Feb-13", 
    "10-Sep-10", "9-Sep-11", "7-Sep-12", "6-Sep-13",
    "26-Nov-10", "25-Nov-11", "23-Nov-12", "29-Nov-13",
    "31-Dec-10", "30-Dec-11", "28-Dec-12", "27-Dec-13"
    ]

    holiday_dates = pd.to_datetime(holiday_dates, dayfirst=True)  

    df["IsHoliday"] = df["Date"].isin(holiday_dates).astype(int)

    df["Weekday"] = df["Date"].dt.weekday
    df["month"] = df["Date"].dt.month
    df["year"] = df["Date"].dt.year

    return df
