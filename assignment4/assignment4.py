import pandas as pd
import numpy as np
import json

# ==============
# Task 1
# ==============

# Task 1a
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']
}

task1_data_frame = pd.DataFrame(data)
print("Task 1a - Original DataFrame:")
print(task1_data_frame)

# Task 1b
task1_with_salary = task1_data_frame.copy()
task1_with_salary['Salary'] = [70000, 80000, 90000]
print("\nTask 1b - DataFrame with Salary:")
print(task1_with_salary)

# Task 1c
task1_older = task1_with_salary.copy()
task1_older['Age'] = task1_older['Age'] + 1
print("\nTask 1c - DataFrame with Age incremented:")
print(task1_older)

# Task 1d
task1_older.to_csv('employees.csv', index=False)


# =============
# Task 2
# =============

# Task 2a
task2_employees = pd.read_csv('employees.csv')
print(task2_employees)

# Task 2b
additional_employees = [
    {"Name": "Eve", "Age": 28, "City": "Miami", "Salary": 60000},
    {"Name": "Frank", "Age": 40, "City": "Seattle", "Salary": 95000}
]
with open('additional_employees.json', 'w') as f:
    json.dump(additional_employees, f)

json_employees = pd.read_json('additional_employees.json')
print(json_employees)

# Task 2c
more_employees = pd.concat([task2_employees, json_employees], ignore_index=True)
print(more_employees)


# ==============
# Task 3
# ==============

# Task 3a
first_three = more_employees.head(3)
print(first_three)

# Task 3b
last_two = more_employees.tail(2)
print(last_two)

# Task 3c
employee_shape = more_employees.shape
print(employee_shape)
# Task 3d
print(more_employees.info())


# ================
# Task 4
# ================

sample_data = """Name,Age,Salary,Hire Date,Department
Alice, 29,50000,2021/01/15, Sales 
Bob, 32, unknown,2020-03-18,MARKETING
 charlie, NaN, 70000,3/25/2019,marketinG
Dana, 41, n/a,2020/12/01, HR
Eve, 24,65000,2021/06/07,  hr
Frank, 32,75000, 2019-07-11,Sales
Bob, 32, unknown,2020-03-18,MARKETING
"""
with open('dirty_data.csv', 'w') as f:
    f.write(sample_data)

# Task 4a
dirty_data = pd.read_csv('dirty_data.csv')
print(dirty_data)

# Task 4b
clean_data = dirty_data.copy()

# Task 4c
clean_data = clean_data.drop_duplicates()
print(clean_data)

# Task 4d
clean_data['Age'] = pd.to_numeric(clean_data['Age'], errors='coerce')
print(clean_data)


# Task 4e
# Replace 'unknown' and 'n/a' with NaN, then convert to numeric
clean_data['Salary'] = clean_data['Salary'].replace(['unknown', 'n/a'], np.nan)
clean_data['Salary'] = pd.to_numeric(clean_data['Salary'], errors='coerce')
print(clean_data)

# Task 4f
age_mean = clean_data['Age'].mean()
salary_median = clean_data['Salary'].median()

clean_data['Age'] = clean_data['Age'].fillna(age_mean)
clean_data['Salary'] = clean_data['Salary'].fillna(salary_median)
print(clean_data)

# Task 4g
clean_data['Hire Date'] = pd.to_datetime(
    clean_data['Hire Date'],
    errors='coerce',
    format = "mixed"
    )
print(clean_data)


# Task 4h
clean_data['Name'] = clean_data['Name'].str.strip().str.upper()
clean_data['Department'] = clean_data['Department'].str.strip().str.upper()
print(clean_data)