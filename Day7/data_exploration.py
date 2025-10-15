import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

# Sample dataset
df = pd.DataFrame({
    "Age": [25, 30, 22, 35, 40, 29, 33, 31],
    "Salary": [50000, 60000, 45000, 80000, 90000, 52000, 75000, 61000],
    "Department": ["HR", "IT", "IT", "Finance", "Finance", "HR", "IT", "Finance"],
    "Gender": ["M", "F", "F", "M", "F", "M", "M", "F"]
})

print("First 5 rows:\n", df.head())
print("\nSummary Statistics:\n", df.describe())
print("\nInfo about dataset:\n")
df.info()

# Statistical exploration

# Mean, median, mode
print("\nMean age:", df["Age"].mean())
print("Median salary:", df["Salary"].median())
print("Mode department:", df["Department"].mode())

# Unique & value counts
print("\nUnique departments:", df["Department"].unique())
print("Gender counts:\n", df["Gender"].value_counts())


# Grouping and exploration
# Average salary by department
avg_salary_dept = df.groupby("Department")["Salary"].mean()
print("\nAverage salary by department:\n", avg_salary_dept)

# Gender distribution per department
gender_count = df.groupby(["Department", "Gender"]).size().unstack()
print("\nGender distribution per department:\n", gender_count)


# Correlation & Relationships

'''
Correlation is the measure to determine the relation between two variables,
used to detect patterns and trends in data an to forecast occurences.

It quantifies how strong the relationship is b/w two variables
Higher the value of coefficient implies strong association.

Positive Correlation: Positive correlation indicates that two variables have a direct 
relationship. As one variable increases, the other variable also increases. For example, there is a positive correlation between height and weight. As people get taller, they also tend to weigh more.

Negative Correlation: Negative correlation indicates that two variables have an inverse
relationship. As one variable increases, the other variable decreases. For example, there is a negative correlation between price and demand. As the price of a product increases, the demand for that product decreases.

Zero Correlation: Zero correlation indicates that there is no relationship between 
two variables. The changes in one variable do not affect the other variable. For example, there is zero correlation between shoe size and intelligence.

**Brief on Conducting Correlation Analysis:**

1. **Identify Variables:** Choose two quantitative (numerical) variables you want to examine.
2. **Collect Data:** Gather reliable data for both variables from sources like surveys, experiments, or records.
3. **Select Correlation Type:** Use **Pearson’s correlation** for linear relationships between continuous data, or **Spearman’s/Kendall’s** for ranked or non-linear data.
4. **Calculate Coefficient:** Compute the correlation using software (e.g., Excel, Python, R) or the correlation formula.
5. **Interpret Results:**

   * Value **+1** → perfect positive relationship
   * Value **–1** → perfect negative relationship
   * Value **0** → no linear relationship

This helps understand how strongly and in what direction two variables are related.



'''

# Correlation between numeric columns
print("\nCorrelation matrix:\n", df.corr(numeric_only=True))

# Sort departments by average salary
print("\nDepartments sorted by avg salary:\n")
print(avg_salary_dept.sort_values(ascending=False))


# Outlier detection

# Using Interquantile Range(IQR) to detect outliers 
Q1 = df["Salary"].quantile(0.25)
Q3 = df["Salary"].quantile(0.75)
IQR = Q3 - Q1

outliers = df[(df["Salary"] < (Q1 - 1.5 * IQR)) | (df["Salary"] > (Q3 + 1.5 * IQR))]
print("\nOutliers based on Salary:\n", outliers)


# using Z score
data = [10, 12, 13, 11, 12, 95]

# Convert to DataFrame (optional)
df2 = pd.DataFrame(data, columns=['Value'])

# Calculate Z-scores
df2['Z_score'] = stats.zscore(df2['Value'])

# Identify outliers (|Z| > 3 is a common threshold)
df2['Outlier'] = df2['Z_score'].apply(lambda x: abs(x) > 3)



df["Department"].value_counts().plot(kind="bar", title="Employee Count by Department")
plt.show()
