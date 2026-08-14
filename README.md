# Movie Ticket Booking System

## 1. Project Overview

The Movie Ticket Booking System is a console-based Python application developed using Object-Oriented Programming (OOP) concepts.

The system allows users to view available movies, book movie tickets, view booking details, cancel bookings, and exit the application.

This project was developed to demonstrate the practical use of OOP concepts, debugging, testing, and basic software development practices.

---

## 2. Project Objectives

The main objectives of this project are:

- To develop a simple movie ticket booking application.
- To demonstrate Object-Oriented Programming concepts.
- To implement functions, classes, and objects.
- To demonstrate encapsulation.
- To demonstrate inheritance and polymorphism.
- To perform debugging using an appropriate debugging tool.
- To document the debugging process.
- To test and verify the final application.

---

## 3. Features

The application provides the following features:

### View Movies

Displays the available movies along with their genres and ticket prices.

### Book Ticket

Allows the user to:

- Enter customer name.
- Enter phone number.
- Select a movie.
- Enter the number of tickets.
- Calculate the total ticket price.
- Create a booking.

### View Booking

Displays the details of the current booking.

### Cancel Booking

Allows the user to cancel the current booking.

### Exit

Closes the application.

---

## 4. Technologies Used

- Programming Language: Python
- Programming Concept: Object-Oriented Programming
- IDE: Visual Studio Code
- Debugging Tool: VS Code Python Debugger
- Version Control: Git
- Repository Hosting: GitHub

---

## 5. Object-Oriented Programming Concepts

### 5.1 Functions

Functions are used to divide the program into smaller and reusable sections.

The project contains functions for operations such as:

- Viewing movies.
- Booking tickets.
- Viewing bookings.
- Cancelling bookings.
- Calculating ticket totals.

---

### 5.2 Classes and Objects

The project uses classes to represent different entities in the movie booking system.

The main classes include:

- `Movie`
- `RegularMovie`
- `PremiumMovie`
- `Customer`
- `Booking`

Objects are created from these classes to represent movies, customers, and bookings.

---

### 5.3 Encapsulation

Encapsulation is demonstrated by keeping important data inside classes and controlling access to that data through methods.

For example, the `Booking` class contains private attributes such as:

```python
self.__customer
self.__movie
self.__tickets

5.4 Inheritance

Inheritance is demonstrated using different movie types.

RegularMovie and PremiumMovie inherit from the parent Movie class.

The structure can be represented as:

Movie
├── RegularMovie
└── PremiumMovie

This allows the child classes to reuse properties and methods from the parent class.

5.5 Polymorphism

Polymorphism is demonstrated through the calculate_price() method.

Different movie types can provide their own implementation of the price calculation.

For example, a regular movie can use the normal ticket price while a premium movie can add a premium charge.

This allows the same method name to behave differently depending on the movie object.

6. Debugging

An intentional logical bug was introduced into the ticket total calculation as required by the project assignment.

The bug was created by using the addition operator + instead of the multiplication operator *.

Buggy Code
def calculate_total(self):
    return self.__movie.calculate_price() + self.__tickets
Test Case

The selected movie was Avatar.

The calculation was:

Base ticket price = ₹250
Premium charge = ₹50
Final ticket price = ₹300
Number of tickets = 3
Expected Result

The expected calculation was:

₹300 × 3 = ₹900

Therefore, the program should display:

Total Amount: ₹900
Actual Result

Because of the bug, the program performed:

₹300 + 3 = ₹303

The program displayed:

Total Amount: ₹303
Root Cause

The root cause was the use of the addition operator + instead of the multiplication operator *.

The program was adding the ticket price and the number of tickets rather than multiplying them.

Debugging Process

The following debugging process was performed:

The program was executed normally.
Avatar was selected.
Three tickets were selected.
The incorrect total of ₹303 was displayed.
The calculate_total() method was identified as the relevant section of code.
A breakpoint was placed on the calculation line.
The program was run using the VS Code Python Debugger.
Program execution paused at the breakpoint.
The relevant variables were inspected.
The ticket price and ticket quantity were checked.
The incorrect + operator was identified as the root cause.
The + operator was replaced with *.
The program was executed again.
The final result of ₹900 was verified.
Final Fix

The incorrect code:

def calculate_total(self):
    return self.__movie.calculate_price() + self.__tickets

was changed to:

def calculate_total(self):
    return self.__movie.calculate_price() * self.__tickets

The corrected calculation is:

₹300 × 3 = ₹900

The final program correctly displayed:

Total Amount: ₹900

A complete debugging report and screenshots are included in DEBUGGING.md.

7. Screenshots and Debugging Evidence

The project contains five screenshots documenting the debugging process.

Screenshot 1 – Identifying the Incorrect Output

The booking system displayed an incorrect total amount of ₹303 for three Avatar tickets.

Screenshot 2 – Locating the Calculation Error

The error was located in the calculate_total() method because the ticket price was added to the number of tickets instead of being multiplied.

Screenshot 3 – Debugging the Calculation

The VS Code Python Debugger was used to stop program execution at the calculation statement.

Screenshot 4 – Inspecting Variables

The debugger was used to inspect the relevant variables during program execution.

Screenshot 5 – Verifying the Corrected Output

After correcting the calculation, the system correctly displayed ₹900 for three Avatar tickets.

8. Project Structure
MOVIE-TICKET-BOOKING-SYSTEM
│
├── main.py
├── movie.py
├── customer.py
├── booking.py
├── README.md
├── DEBUGGING.md
│
└── screenshots
    ├── 1.png
    ├── 2.png
    ├── 3.png
    ├── 4.png
    └── 5.png
9. How to Run the Project
Step 1: Install Python

Make sure Python is installed on your computer.

Check the installation using:

python --version
Step 2: Open the Project

Open the MOVIE-TICKET-BOOKING-SYSTEM folder in Visual Studio Code.

Step 3: Open the Terminal

In Visual Studio Code, open:

Terminal → New Terminal
Step 4: Run the Application

Use:

python main.py
Step 5: Use the Menu

The application displays:

1. View Movies
2. Book Ticket
3. View Booking
4. Cancel Booking
5. Exit

Enter the appropriate number to perform an operation.

10. Testing

The application was tested using the available menu options.

Test 1 – View Movies

The system successfully displays the available movies, genres, and ticket prices.

Test 2 – Book Ticket

The system successfully accepts customer details, movie selection, and ticket quantity and calculates the total price.

Test 3 – View Booking

The system successfully displays the current booking information.

Test 4 – Cancel Booking

The system allows the current booking to be cancelled.

Test 5 – Exit

The system successfully exits the application.

Test 6 – Debugging

The intentional calculation bug was successfully reproduced, investigated using the VS Code Python Debugger, fixed, and tested again.

11. Learning Outcomes

This project provided practical experience with:

Python programming.
Functions.
Classes and objects.
Encapsulation.
Inheritance.
Polymorphism.
Method overriding.
Object-oriented design.
Debugging.
Breakpoints.
Variable inspection.
Testing.
Git and GitHub.
12. Documentation

This project contains:

README.md

Contains the project overview, features, OOP concepts, debugging summary, screenshots, project structure, setup instructions, and testing information.

DEBUGGING.md

Contains the complete debugging report including:

Bug description.
Expected result.
Actual result.
Root cause.
Debugging steps.
Screenshots.
Final fix.
Conclusion.
13. Project Status

The Movie Ticket Booking System has been implemented and tested successfully.

The project demonstrates the required Object-Oriented Programming concepts:

Functions
Classes and Objects
Encapsulation
Inheritance
Polymorphism

The debugging requirement was completed using the VS Code Python Debugger.

The intentional bug was identified, investigated, fixed, and verified successfully.

Project Status: Completed