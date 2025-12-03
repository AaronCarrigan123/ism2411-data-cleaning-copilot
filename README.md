# ISM 2411 Data Cleaning Project

This repository contains a Python project for cleaning a messy sales dataset.  
The project was completed as part of the ISM 2411 course at the University of South Florida, Muma College of Business.

## Project Structure

ism2411-data-cleaning-copilot/
├── data/
│ ├── raw/
│ │ └── sales_data_raw.csv
│ └── processed/
│ └── sales_data_clean.csv
├── src/
│ └── data_cleaning.py
├── README.md
└── reflection.md

## How to Run

1. Ensure Python 3.x is installed.
2. Install dependencies:

pip install pandas

3. Run the cleaning script:

python src/data_cleaning.py

4. The cleaned CSV will be saved in:

data/processed/sales_data_clean.csv

## Purpose

The project demonstrates a complete data cleaning pipeline in Python:
- Standardizes column names
- Strips whitespace from text columns
- Converts numeric fields and handles missing values
- Removes invalid or negative values

It also shows responsible use of GitHub Copilot as a coding assistant.