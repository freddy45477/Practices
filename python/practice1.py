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



#learn to do while loops to repeat a function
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
"""
#improving the to do list
tasks = []

while True:
    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Select an option: ")

    if choice == "1":
        add_task = input("Add a task: ")
        tasks.append(add_task)
        print("task added")

    elif choice == "2":
        if tasks == []:
            print ("tasks is empty")
        else:
            for task in tasks:
                print(task)

    elif choice == "3":
        print("Deleting tasks...")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option!")

    

