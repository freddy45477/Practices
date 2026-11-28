"""
#calculator 
def calculate_total(price, quantity):
    # Your code here
    return price * quantity


# Call your function here
total = calculate_total(9, 3)


# Print the result here
print(total)

#dictionary, manually add the employee
employees = [
    {"name": "John", "department": "IT"},
    {"name": "Sarah", "department": "HR"},
    {"name": "Michael", "department": "Engineering"},
    {"name": "Jessica", "department": "Finance"}
]

#input

employees = []

def register_employee():
    name = input("Enter employee name: ")
    department = input("Enter department: ")
    age = input("Enter Age: ")
    salary = input("Enter Hour Salary: ")

    employee = {
        "name": name,
        "department": department,
        "age": age,
        "salary": salary
    }

    employees.append(employee)

    print("Employee successfully registered!")

register_employee()

print(employees)


"""
employees = []

def add_employees():
      

        name = input("Enter Name: ")
        department = input("Enter Department: ")
        age = int(input("Enter Age: "))
        salary = float(input("Enter Hourly Salary: "))

        employee = {
            "name": name,
            "department": department,
            "age": age,
            "salary": salary
        }

        employees.append(employee)

        print("Employee successfully registered")
        print(employees)

while True:

    add_employees()
    choice = input("Do you want to register another employee(y/n): ")
    if choice == "y":
        continue
    else:
        break



    

