# assignment2.py

# task 2
import csv
import traceback
import os

def read_employees():
    employees_dict = {}
    rows = []
    
    try:
        with open("../csv/employees.csv", "r") as file:
            csv_reader = csv.reader(file)
            fields = next(csv_reader)
            employees_dict["fields"] = fields
            
        
            for row in csv_reader:
                rows.append(row)
            
            employees_dict["rows"] = rows
            
    except Exception as e:
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()
        for trace in trace_back:
            stack_trace.append(f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}')
        print(f"Exception type: {type(e).__name__}")
        message = str(e)
        if message:
            print(f"Exception message: {message}")
        print(f"Stack trace: {stack_trace}")
    
    return employees_dict

# Create global variable
employees = read_employees()




#3
def column_index(column_name):
    return employees["fields"].index(column_name)

employee_id_column = column_index("employee_id")
print(f"Employee ID column index: {employee_id_column}")


#4 
def first_name(row_number):
    first_name_index = column_index("first_name")
    return employees["rows"][row_number][first_name_index]
# 5
def employee_find(employee_id):
    def employee_match(row):
        return int(row[employee_id_column]) == employee_id
    
    matches = list(filter(employee_match, employees["rows"]))
    return matches
#6
def employee_find_2(employee_id):
    matches = list(filter(lambda row: int(row[employee_id_column]) == employee_id, employees["rows"]))
    return matches
#7

def sort_by_last_name():
    last_name_index = column_index("last_name")
    employees["rows"].sort(key=lambda row: row[last_name_index])
    return employees["rows"]


#8 
def employee_dict(row):
    result = {}
    fields = employees["fields"]
    
    for i in range(1, len(fields)):
        result[fields[i]] = row[i]
    
    return result

# using zip
def employee_dict_zip(row):
    fields = employees["fields"]
    # Skip first field (employee_id)
    return dict(zip(fields[1:], row[1:]))

#9
def all_employees_dict():
    result = {}
    for row in employees["rows"]:
        # Keep as string to match what the test expects
        emp_id = row[employee_id_column]  # No int() conversion
        result[emp_id] = employee_dict(row)
    return result




#10

def get_this_value():
    return os.getenv("THISVALUE")

#11
import custom_module

def set_that_secret(new_secret):
    custom_module.set_secret(new_secret)

# Test it
set_that_secret("my_new_secret")
print("Custom module secret:", custom_module.secret)

#12

def read_minutes():
    def read_single_minutes(filename):
        result = {}
        rows = []
        
        try:
            with open(filename, "r") as file:
                csv_reader = csv.reader(file)
                fields = next(csv_reader)
                result["fields"] = fields
                
                for row in csv_reader:
                    rows.append(tuple(row))  # Convert to tuple
                
                result["rows"] = rows
                
        except Exception as e:
            print(f"Error reading {filename}: {e}")
        
        return result
    
    minutes1 = read_single_minutes("../csv/minutes1.csv")
    minutes2 = read_single_minutes("../csv/minutes2.csv")
    
    return minutes1, minutes2

#global variables
minutes1, minutes2 = read_minutes()
print("minutes1:", minutes1)
print("minutes2:", minutes2)

#13

def create_minutes_set():
    set1 = set(minutes1["rows"])
    set2 = set(minutes2["rows"])
    return set1.union(set2)

# global variable
minutes_set = create_minutes_set()
print("Minutes set:", minutes_set)

#14 
from datetime import datetime

def create_minutes_list():
    minutes_list = list(minutes_set)
    converted = list(map(
        lambda x: (x[0], datetime.strptime(x[1], "%B %d, %Y")),
        minutes_list
    ))
    return converted

#global variable
minutes_list = create_minutes_list()
print("Minutes list with datetime:", minutes_list)

#15 
def write_sorted_list():
    minutes_list.sort(key=lambda x: x[1])
    
    converted = list(map(
        lambda x: (x[0], x[1].strftime("%B %d, %Y")),
        minutes_list
    ))
    
    with open("./minutes.csv", "w", newline="") as file:
        csv_writer = csv.writer(file)
        csv_writer.writerow(minutes1["fields"])
        csv_writer.writerows(converted)
    
    return converted

