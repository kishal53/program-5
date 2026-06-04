# Employee Management System Using Multilevel Inheritance

## 1. Project Description

This Python-based Employee Management System demonstrates the implementation of Object-Oriented Programming (OOP) concepts, particularly multilevel inheritance, method overriding, constructors, and destructors. The program allows users to create and manage three types of objects: Person, Employee, and Manager. It provides a menu-driven interface for object creation and displaying stored information. The application also demonstrates inheritance relationships between classes and proper resource cleanup using destructors.

---

# 2. Variables Used

| Variable Name   | Purpose                                                                                  |
| --------------- | ---------------------------------------------------------------------------------------- |
| name            | Stores the name of a Person, Employee, or Manager.                                       |
| age             | Stores the age of a Person, Employee, or Manager.                                        |
| emp_id          | Stores the unique employee identification number.                                        |
| salary          | Stores the salary of an Employee or Manager.                                             |
| department      | Stores the department managed by a Manager.                                              |
| person          | Stores the Person object created by the user.                                            |
| employee        | Stores the Employee object created by the user.                                          |
| manager         | Stores the Manager object created by the user.                                           |
| choice          | Stores the main menu option selected by the user.                                        |
| sub             | Stores the submenu option selected for viewing details.                                  |
| prompt          | Stores the message displayed to the user while taking input in the get_input() function. |
| cast            | Stores the data type used for input conversion and validation.                           |
| self.name       | Instance variable storing the object's name.                                             |
| self.age        | Instance variable storing the object's age.                                              |
| self.emp_id     | Instance variable storing the employee ID.                                               |
| self.salary     | Instance variable storing the employee salary.                                           |
| self.department | Instance variable storing the manager's department.                                      |

---

# 3. Concepts Used

### Object-Oriented Programming (OOP)

The project follows the OOP approach by creating classes and objects to represent real-world entities.

### Classes and Objects

* Person, Employee, and Manager are classes.
* Objects of these classes are created dynamically based on user input.

### Constructor (**init**)

Constructors are used to initialize object attributes when an object is created.

### Destructor (**del**)

Destructors are used to display messages when objects are deleted and memory is released.

### Inheritance

The project demonstrates multilevel inheritance:

* Person → Employee → Manager

### Method Overriding

The display() method is overridden in Employee and Manager classes to extend the functionality of the parent class method.

### super() Function

The super() function is used to access constructors and methods of parent classes, reducing code duplication.

### Encapsulation

Data such as name, age, employee ID, salary, and department are stored within class objects and accessed through methods.

### Exception Handling

The try-except block is used in the get_input() function to validate user input and prevent program crashes.

### Menu-Driven Programming

A menu-based interface allows users to interact with the system through different options.

### Pattern Matching

The match-case statement is used for efficient menu selection and control flow management.

### Functions

Separate functions are used for input validation, menu display, and program execution to improve modularity and code organization.
