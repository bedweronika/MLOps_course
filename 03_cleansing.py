import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# Step 1: Load the titanic dataset
df = pd.read_csv("https://raw.githubusercontent.com/datasciencedojo/datasets/refs/heads/master/titanic.csv")

# Step 2: Preview raw data
print("Initial dataset shape: ", df.shape)
print(df.head())

# Step 3: Check for missing values
print("\nMissing Values: ")
print(df.isnull().sum())

# Step 4: Check for missing values with the median
df['Age'] = df['Age'].fillna(df['Age'].median())

# Step 5: Drop rows with missing 'Embarked' values
df.dropna(subset=['Embarked'], inplace=True)

# Step 6: Drop any duplicate rows
df.drop_duplicates(inplace=True)

# Step 7: NOrmalize the 'Fare' column to a [0, 1] scale
scaler = MinMaxScaler()
df['Fare_Normalized'] = scaler.fit_transform(df[['Fare']])

# Step 8: Standarize the 'Age' column to mean=0, std=1
standarizer = StandardScaler()
df['Age_Standarized'] = standarizer.fit_transform(df[['Age']])

# Step 9: Print cleaned staset summary
print("\nPost-cleaning data shape: ", df.shape)
print(df[['Age', 'Age_Standarized', 'Fare', 'Fare_Normalized']].head())

# Step 10: Optionally save the cleaned dataset
df.to_csv("./Module_Clip3/titanic_cleaned.csv", index=False)