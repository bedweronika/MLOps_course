import pandas as pd
from ydata_profiling import ProfileReport

# load csv file
df = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/refs/heads/master/tips.csv")
print(df.head())

#full data profiling
profile = ProfileReport(df, title="Data Profile Report", explorative=True)
profile.to_file("./Module_Clip1/tips_profile.html")