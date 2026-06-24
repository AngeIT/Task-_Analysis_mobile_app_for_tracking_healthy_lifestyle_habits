import pandas as pd

def extract_to_numeric(df):
    df = df.copy()

    df['Duration'] = pd.to_numeric(
        df['Duration'].str.replace(' min', '', regex=False),
        errors='coerce'
    )

    df['Calories'] = pd.to_numeric(
        df['Calories'].str.split().str[0],
        errors='coerce'
    )

    return df


def duplicate_remove(df):
    return df.drop_duplicates(ignore_index=True)


def rows_remove(df):
    return df.dropna(subset=['Username']).reset_index(drop=True)


def data_standardization(df):
    activity_map = {
        'swim': 'swimming',
        'swimm': 'swimming',
        'walk': 'walking'
    }

    df['Activity'] = (
        df['Activity']
        .str.strip()
        .str.lower()
        .replace(activity_map)
    )

    return df


def prepare_data(df):
    required = {'Duration', 'Calories', 'Activity', 'Username'}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    
    return (
        df.pipe(extract_to_numeric)
        .pipe(duplicate_remove)
        .pipe(rows_remove)
        .pipe(data_standardization)
    )