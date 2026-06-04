class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"  Name    : {self.name}")
        print(f"  Age     : {self.age}")

    def __del__(self):
        print(f"[Destructor] Person '{self.name}' has been destroyed.")


class Employee(Person):
    def __init__(self, name, age, emp_id, salary):
        super().__init__(name, age)
        self.emp_id = emp_id
        self.salary = salary

    def display(self):
        super().display()
        print(f"  Emp ID  : {self.emp_id}")
        print(f"  Salary  : {self.salary}")

    def __del__(self):
        print(f"[Destructor] Employee '{self.name}' has been destroyed.")


class Manager(Employee):
    def __init__(self, name, age, emp_id, salary, department):
        super().__init__(name, age, emp_id, salary)
        self.department = department

    def display(self):
        super().display()
        print(f"  Dept    : {self.department}")

    def __del__(self):
        print(f"[Destructor] Manager '{self.name}' has been destroyed.")


def get_input(prompt, cast=str):
    while True:
        try:
            return cast(input(prompt).strip())
        except ValueError:
            print(f"  [!] Invalid input. Please try again.")


def show_menu():
    print("Choose an operation: ")
    print("  1. Create a Person")
    print("  2. Create an Employee")
    print("  3. Create a Manager")
    print("  4. Show Details")
    print("  5. Exit")
    print("=" * 40)


def show_details_menu():
    print("\n  --- Show Details ---")
    print("  1. Person")
    print("  2. Employee")
    print("  3. Manager")


def main():
    person   = None
    employee = None
    manager  = None

    while True:
        show_menu()
        choice = input("  Enter your choice: ").strip()

        match choice:

            case "1":
                print("\n  -- Create a Person --")
                name = get_input("  Name : ")
                age  = get_input("  Age  : ", int)
                person = Person(name, age)
                print(f"\n  ✔ Person created with name: {name} and age: {age}")
                print("  --- choose another option ---")

            case "2":
                print("\n  -- Create an Employee --")
                name   = get_input("  Name        : ")
                age    = get_input("  Age         : ", int)
                emp_id = get_input("  Employee ID : ")
                salary = get_input("  Salary      : ", float)
                employee = Employee(name, age, emp_id, salary)
                print(f"\n  ✔ Employee created with name: {name}, age: {age}, "
                      f"id: {emp_id} and salary: {salary}")
                print("  --- choose another option ---")

            case "3":
                print("\n  -- Create a Manager --")
                name       = get_input("  Name        : ")
                age        = get_input("  Age         : ", int)
                emp_id     = get_input("  Employee ID : ")
                salary     = get_input("  Salary      : ", float)
                department = get_input("  Department  : ")
                manager = Manager(name, age, emp_id, salary, department)
                print(f"\n  ✔ Manager created with name: {name}, age: {age}, "
                      f"id: {emp_id}, salary: {salary} and department: {department}")
                print("  --- choose another option ---")

            case "4":
                show_details_menu()
                sub = input("  Enter your choice:  ").strip()

                match sub:
                    case "1":
                        if person:
                            print("\n  -- Person Details --")
                            person.display()
                        else:
                            print("  [!] No Person object exists yet.")

                    case "2":
                        if employee:
                            print("\n  -- Employee Details --")
                            employee.display()
                        else:
                            print("  [!] No Employee object exists yet.")

                    case "3":
                        if manager:
                            print("\n  -- Manager Details --")
                            manager.display()
                        else:
                            print("  [!] No Manager object exists yet.")

                    case _:
                        print("  [!] Invalid sub-option.")

                print("  --- choose another option ---")

            case "5":
                print("\n  Exiting the system. All resources have been freed.")
                # Explicitly delete objects to trigger destructors before exit
                del person
                del employee
                del manager
                print("\n  Goodbye!\n")
                break

            case _:
                print("  [!] Invalid choice. Please enter 1–5.")


if __name__ == "__main__":
    main()