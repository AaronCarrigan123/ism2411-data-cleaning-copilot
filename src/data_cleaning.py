"""
data_cleaning.py

This script loads the raw sales dataset, applies a series of data cleaning steps,
and saves a cleaned version into the processed directory. 

Cleaning steps include:
- Standardizing column names
- Stripping whitespace
- Handling missing values
- Removing invalid rows (negative prices or quantities)
"""

import pandas as pd

# -------------------------------------------------------------------
# Function Definitions (Copilot-assisted)
# -------------------------------------------------------------------

def load_data(file_path: str):
    """
    Load the raw sales CSV file into a pandas DataFrame.
    """
    df = pd.read_csv(file_path)
    return df


def clean_column_names(df: pd.DataFrame):
    """
    Standardize column names by making them lowercase and replacing
    spaces with underscores.
    """
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    return df


def handle_missing_values(df: pd.DataFrame):
    """
    Handle missing values in 'price' and 'quantity'.
    Drop rows with missing prices or quantities to keep data consistent.
    """
    df = df.dropna(subset=['price', 'quantity'])
    return df


def remove_invalid_rows(df: pd.DataFrame):
    """
    Remove rows with invalid data: negative quantity or price.
    Negative values are considered data entry errors.
    """
    df = df[(df['price'] >= 0) & (df['quantity'] >= 0)]
    return df


# -------------------------------------------------------------------
# Main execution block
# -------------------------------------------------------------------
if __name__ == "__main__":
    # File paths for raw input data and cleaned output data
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    # Run the data cleaning pipeline
    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)

    # Save the cleaned dataset
    df_clean.to_csv(cleaned_path, index=False)

    print("Cleaning complete. First few rows:")
    print(df_clean.head())
