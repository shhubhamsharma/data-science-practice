'''
Day 6 — Data Cleaning & Handling Missing 
Values in Pandas.

By now, you know how to:
- Create DataFrames
- Filter, sort, and group data
- Perform aggregations and top-N queries
- Use SQL-style queries in Pandas

Today’s focus is on making your dataset clean and
ready for analysis — an essential 
skill in any Data Science workflow.
'''

# Identifying missing values

'''
df.isna()
df.isnull()
df.info()
'''

# Dropping missing values

'''
df.dropna()
'''

# Filling missing data
'''
df.fillna(0)
df["Score"].fillna(df["Score"].mean(), inplace=True)
df["Age"].fillna(df["Age"].median(), inplace=True)
df["Name"].fillna("Unknown", inplace=True)
'''

# Replacing Values
'''
df["City"].replace("Delhi", "New Delhi", inplace=True)
df["Gender"].replace({"M": "Male", "F": "Female"}, inplace=True)
'''

# Removing Duplicates
'''
df.duplicated()
df.drop_duplicates(inplace=true)
'''

# Handling Outliers
'''
df[df["Age].between(20,60)]
'''

# Adding Categories/Derived Columns

'''
df["Category"]="Low"
df.loc[df["Score"]>60,"Category"]="Medium"
df.loc[df["Score"]80,"Category"]="High"
'''

# -----------------------------------------
# 📘 Day 6: Data Cleaning & Handling Missing Values
# -----------------------------------------

import pandas as pd
import numpy as np

data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve", "Frank", "Alice", None],
    "City": ["Delhi", "Mumbai", "Delhi", np.nan, "Pune", "Bangalore", "Delhi", "Mumbai"],
    "Score": [65, 80, np.nan, 90, 75, 85, 65, 92],
    "Age": [25, 30, 35, 40, np.nan, 29, 25, 33],
    "Gender": ["F", "M", "M", "M", "F", "M", "F", "F"]
}

df = pd.DataFrame(data)
print("Original Data:\n", df)


# Find all rows with missing values in your dataset.
print(df.isna().sum())

# Drop all rows where City is missing.
df_clean_city =df.dropna(subset=["City"],inplace=True)
print(df_clean_city)

# Fill missing Score with average and Age with median.
df.fillna({"Score":df["Score"].mean()},inplace=True)
print(df)
# Replace Gender codes with full strings (M → Male, F → Female).
df.replace({"M":"Male","F":"Female"},inplace=True)
print(df)
# Remove duplicate rows.
df.drop_duplicates(inplace=True)
# Create a Category column based on Score:
df["Category"]="Low"

df.loc[df["Score"]>60,"Category"]="Medium"
df.loc[df["Score"]>85,"Category"]="High"
print(df)
# High > 80, Medium 60–80, Low < 60

df.to_csv("./cleaned_data.csv",index=False)
