import pandas as pd

# Step 1: Load the CSV file into a Data Frame
csv_file = '.\Module_Clip2\HRIS.csv'
df = pd.read_csv(csv_file, sep=";")

# Step 2: Display the first few rows of the Data Frame
print(df.head())

# Step 3: Display basic information about Data Frame
print(df.info())

# Step 4: 
print(df.describe())