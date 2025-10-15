'''
Day 7 Exercises

Find the department with the highest average salary.

Get the median salary of male and female employees separately.

Find employees whose salaries are above the department average.

Detect outliers in the Age column using IQR.

(Optional) Plot a histogram of Salary.
'''

import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

# Sample dataset
df = pd.DataFrame({
    "Age": [25, 30, 22, 35, 40, 29, 33, 65],
    "Salary": [50000, 60000, 45000, 80000, 90000, 52000, 75000, 61000],
    "Department": ["HR", "IT", "IT", "Finance", "Finance", "HR", "IT", "Finance"],
    "Gender": ["M", "F", "F", "M", "F", "M", "M", "F"]
})

avg_dept_salary=df.groupby("Department")["Salary"].mean()

print(avg_dept_salary.idxmax())

median_dept_salary=df.groupby("Gender")["Salary"].median()
print(median_dept_salary)

df_employee = df[df["Salary"] > df["Department"].map(avg_dept_salary)]
print("\nEmployees with salaries above department average:\n", df_employee)
# .map() allows you to "bring in" the per-department average into each
#  row, making a row-wise comparison possible.

Q1 = df["Age"].quantile(0.25)
Q3 = df["Age"].quantile(0.75)
IQR = Q3 - Q1

outliers = df[(df["Age"] < (Q1 - 1.5 * IQR)) | (df["Age"] > (Q3 + 1.5 * IQR))]
print("\nOutliers based on Age:\n", outliers)


df["Salary"].plot(kind="hist", title="Employee Count by Department")
plt.show()


