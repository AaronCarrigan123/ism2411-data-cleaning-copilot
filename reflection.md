# Reflection: Data Cleaning Project

## What Copilot Generated
I used GitHub Copilot to generate several Python functions for cleaning the sales dataset. Specifically, Copilot suggested initial code for functions like `load_data()`, `clean_column_names()`, and `remove_invalid_rows()`. I prompted Copilot by adding comments and partial function definitions, and it produced working Python code that handled basic data loading, column standardization, and row filtering.

## What I Modified
I made several important changes to Copilot’s suggestions:  
- Updated column names handling to strip whitespace and handle variations like "qty" or "quantity".  
- Added `strip_text_whitespace()` to clean product and category names.  
- Modified `remove_invalid_rows()` to convert `price` and `quantity` to numeric, coerce errors, and drop invalid rows. This was necessary because the raw CSV contained strings and missing values that Copilot’s original code did not handle.  
- Adjusted all functions to dynamically detect column names rather than hardcoding them.

## What I Learned
I learned that even with AI-assisted coding, it is essential to carefully review and test generated code, especially for real-world messy data. Copilot is a strong tool for boilerplate code, but it cannot anticipate every data inconsistency.  
From this project, I reinforced my understanding of pandas operations like `dropna`, `to_numeric`, and boolean filtering. I also learned to systematically plan a cleaning pipeline: load data, standardize names, fix strings, handle missing values, and remove invalid rows. Finally, I gained practical experience in combining AI assistance with critical thinking to produce reliable, clean data outputs.
