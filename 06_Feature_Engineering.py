# Normalization and scalling
# Encoding Cathegorical variables
# handling missing data
# basic transformations

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from ydata_profiling import ProfileReport

# 1. Load Dataset
df = pd.read_csv(".\Module_Clip6\heart.csv")
print("Dataset shape:", df.shape)
print(df.head())

# 2. Check and Handle Missing value (if any)
print("\nMissing values:\n", df.isnull().sum())

# 3. Encode a Binary Categorical Feature
print("\n", df.info())
df['sex'] = df['sex'].map({0: 'Female', 1: "Male"}) # Temporarly make it categorical
df['sex_encoded'] = df['sex'].map({'Female': 0, 'Male': 1}) # Re-encode

print("\nEncoded 'sex' column preview:\n", df[['sex', 'sex_encoded']].head())

# 4. Feature Creation - BMI Feature
df['chol_age_ratio'] = df['chol'] / (df['age'] + 1) # avoid division by 0
print("\nNew feature 'chol_age_ratio' preview :\n", df[['chol', 'age', 'chol_age_ratio']].head())

# 5. Normalize Numerical Feature
scaler = StandardScaler()
df[['trestbps_scaled', 'chol_age_ratio_scaled']] = scaler.fit_transform(df[['trestbps', 'chol_age_ratio']])
print("\nScalled features preview :\n", df[['trestbps', 'trestbps_scaled', 'chol_age_ratio_scaled']].head())

# 6. Validate with profiling
profile = ProfileReport(df, title="Heart Disease Feature Engineering Report", explorative=True)
profile.to_file(".\Module_Clip6\heart_feature_engineering_report.html")

print("\n Profiling report saved: 'heart_feature_engineering_report.html' ")