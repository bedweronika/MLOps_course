# Build batch Pipiline in Python
# Ingest -> clean -> feature eingineering -> validate -> export

import pandas as pd
import seaborn as sns
from ydata_profiling import ProfileReport
from datetime import datetime
import os

# 1. Load data
def load_data():
    df = sns.load_dataset("titanic")
    return df

# 2. Clean Data
def clean_data(df):
    df = df.dropna(subset=['embarked']).copy()                  # handle missing valyes for 'embarked'
    df.loc[:, "age"] = df['age'].fillna(df['age'].median())     # calculate median
    df.loc[:, "embark_town"] = df["embark_town"].fillna("Unknown")      # handle mising values for "embark_town"
    print("/n", df.sample(5), "\n")
    return df

# 3. Feature engineering
def engineer_features(df):
    # Create new feature : age group
    df["age_group"] = pd.cut(df["age"], bins=[0, 12, 18, 35, 60, 120], labels=['Child', 'Teen', 'YoundAdult', 'Adult', 'Senior'])
    # encode 'sex' as binary
    df['sex_encoded'] = df["sex"].map({"male": 0, "Female": 1})
    print("/n", df.sample(5), "\n")

# 4. Validate data
def validate_data(df):
    # Create a profiling report for manual review
    profile = ProfileReport(df, title="Titanic Data Report", explorative=True)
    print("./Module_Clip7/" + "titanic_data_profile.html")
    profile.to_file("./Module_Clip7/" + "titanic_data_profile.html")


# 5. Export cleaned data
def export_data(df):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    df.to_csv(f".\Module_Clip7\output\\titanic_clened_{timestamp}.csv", index=False)

# 6. Main Function
def main():
    df = load_data()
    clean_data(df)
    engineer_features(df)
    validate_data(df)
    export_data(df)


if __name__ == "__main__":
    main()