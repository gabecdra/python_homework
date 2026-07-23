# Task 3

import csv

employees = []
with open("../csv/employees.csv", "r") as file:
    csv_reader = csv.reader(file)
    for row in csv_reader:
        employees.append(row)

employee_names = [f"{row[1]} {row[2]}" for row in employees[1:]]
print("Employee names:")
print(employee_names)

names_with_e = [name for name in employee_names if 'e' in name.lower()]
print("\nNames containing 'e':")
print(names_with_e)