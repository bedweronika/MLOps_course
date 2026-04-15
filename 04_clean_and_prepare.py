"""
Validation Types:
- Type checking
- range validation
- Null checks and handling
- Unique vs. duplicate values checks
- value disribution anomalies

Tools:
- pandas
- ydata-profiling
- JSON/CSV format
"""

import pandas as pd
from ydata_profiling import ProfileReport

# Load Dataset
df = pd.read_csv(".\Module_Clip4\heart_cleveland_upload.csv")

# Preview Data
print('____ HEAD ____')
print(df.head())
print('\n____ INFO ____')
print(df.info())
print('\n____ SUMNARY STATISTICS ____')
print(df.describe())

# Check for Missing Values and Duplicates
print('\n____ NULL VALUES ____')
print(df.isnull().sum())
print('\n____ DUPLICATES ____')
print(df.duplicated().sum())

# Handle Duplicates and missing values
df = df.drop_duplicates()
df = df.fillna(df.median(numeric_only=True))

# Data type Conversion for Label Column (if needed)
# Change 'target' to 'condition' based on accual dataset
if df['condition'].dtype != 'int64':
    df['condition'] = df['condition'].astype(int)

# Generate Data Profile Report
profile = ProfileReport(df, title="Heart Disease Data Profile", explorative=True)
profile.to_file(".\Module_Clip4\heart_data_profile.html")

# Export Cleaned Dataset
df.to_csv(".\Module_Clip4\\validateheart_data.csv", index=True)
df.to_json(".\Module_Clip4\\validateheart_data.json", orient="records", lines=True)

print("Data validation completed. Files exported.")