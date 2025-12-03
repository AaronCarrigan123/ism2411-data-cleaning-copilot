"""
data_cleaning.py

This script loads the raw sales dataset, cleans it, and saves a processed version.
Cleaning steps include:
- Standardizing column names
- Stripping whitespace from text columns
- Converting price and quantity to numeric
- Handling missing values consistently
- Removing invalid rows (negative or non-numeric price/quantity)
"""

import pandas as pd

# -------------------------------------------------------------------
# Function Definitions
# -------------------------------------------------------------------

def load_data(file_path: str) -> pd.DataFrame:
    """
    Load the raw sales CSV file into a pandas DataFrame.
    """
    df = pd.read_csv(file_path)
    return df


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardize column names:
    - lowercase
    - strip whitespace
    - replace spaces with underscores
    """
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    return df


def strip_text_whitespace(df: pd.DataFrame) -> pd.DataFrame:
    """
    Strip leading/trailing whitespace from all string columns
    """
    str_cols = df.select_dtypes(include='object').columns
    for col in str_cols:
        df[col] = df[col].str.strip()
    return df


def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Drop rows where price or quantity is missing
    """
    # Identify columns
    price_col = [c for c in df.columns if 'price' in c][0]
    quantity_col = [c for c in df.columns if 'qty' in c or 'quantity' in c][0]

    df = df.dropna(subset=[price_col, quantity_col])
    return df


def remove_invalid_rows(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove rows with invalid or negative price/quantity
    """
    # Identify columns
    price_col = [c for c in df.columns if 'price' in c][0]
    quantity_col = [c for c in df.columns if 'qty' in c or 'quantity' in c][0]

    # Convert to numeric, coerce errors to NaN
    df[price_col] = pd.to_numeric(df[price_col], errors='coerce')
    df[quantity_col] = pd.to_numeric(df[quantity_col], errors='coerce')

    # Drop rows with NaN
    df = df.dropna(subset=[price_col, quantity_col])

    # Keep only non-negative values
    df = df[(df[price_col] >= 0) & (df[quantity_col] >= 0)]
    return df


# -------------------------------------------------------------------
# Main execution block
# -------------------------------------------------------------------
if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    # Run data cleaning pipeline
    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = strip_text_whitespace(df_clean)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)

    # Save cleaned data
    df_clean.to_csv(cleaned_path, index=False)

    print("Cleaning complete. First few rows:")
    print(df_clean.head())
