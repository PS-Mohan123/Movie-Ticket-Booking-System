# Debugging Report
## Movie Ticket Booking System

## 1. Bug Description

An intentional bug was introduced into the Movie Ticket Booking System to demonstrate the debugging process.

The bug was introduced in the `calculate_total()` method of the `Booking` class in `booking.py`.

The purpose of this bug was to demonstrate how a logical error can be identified and fixed using the VS Code Python Debugger.

The correct calculation should multiply the ticket price by the number of tickets. However, the multiplication operator `*` was intentionally replaced with the addition operator `+`.

### Buggy Code

```python
def calculate_total(self):
    return self.__movie.calculate_price() + self.__tickets

Because of this error, the program added the ticket price and the number of tickets

##2. Expected Result

The movie selected during testing was Avatar.

Avatar is a Premium Movie.

The pricing was:

Base ticket price: ₹250
Premium charge: ₹50
Final ticket price: ₹300
Number of tickets: 3

Therefore, the expected total amount was:

₹300 × 3 = ₹900

The program should display:

Total Amount: ₹900

##3. Actual Result

After the intentional bug was introduced, the program used the addition operator instead of the multiplication operator.

The program performed the following calculation:

₹300 + 3 = ₹303

Therefore, the program displayed:

Total Amount: ₹303

This result was incorrect.

The expected total was ₹900, but the program displayed ₹303.

##4. Root Cause

The root cause of the bug was the incorrect arithmetic operator used in the calculate_total() method.

The buggy statement was:

return self.__movie.calculate_price() + self.__tickets

The + operator performs addition.

Therefore, when the ticket price was ₹300 and the number of tickets was 3, the program calculated:

300 + 3 = 303

However, the purpose of the method is to calculate the total cost of all tickets.

Therefore, the ticket price must be multiplied by the number of tickets.

The correct operation is:

300 × 3 = 900

##5. Debugging Steps
Step 1: Reproduce the Bug

The Movie Ticket Booking System was started normally.

The booking option was selected.

Avatar was selected as the movie.

Three tickets were booked.

The program displayed:

Movie: Avatar
Tickets: 3
Total Amount: ₹303

The expected result was ₹900.

Therefore, the incorrect output confirmed that there was a calculation error.

Step 2: Identify the Relevant Code

The ticket total calculation was located in the calculate_total() method of the Booking class in booking.py.

The code was:

def calculate_total(self):
    return self.__movie.calculate_price() + self.__tickets

The use of the + operator was identified as suspicious because the total ticket cost should be calculated by multiplication.

Step 3: Set a Breakpoint

A breakpoint was placed on the calculation line in booking.py:

return self.__movie.calculate_price() + self.__tickets

The breakpoint was created using the VS Code Python Debugger.

This allowed the program execution to pause at the calculation statement.

Step 4: Start the Debugger

The program was started using the VS Code Python Debugger.

The same booking process was performed again:

Movie: Avatar
Ticket price: ₹300
Number of tickets: 3

The debugger paused execution at the breakpoint.

Step 5: Inspect the Variables

The variables were inspected using the debugging tools in VS Code.

The ticket price was ₹300 and the number of tickets was 3.

The calculation being performed was:

300 + 3

which resulted in:

303

This confirmed that the program was using addition instead of multiplication.

Step 6: Identify the Root Cause

After inspecting the calculation and the variable values, the root cause was identified.

The calculate_total() method used the + operator instead of the * operator.

This caused the program to calculate the total incorrectly.

Step 7: Fix the Bug

The incorrect code:

def calculate_total(self):
    return self.__movie.calculate_price() + self.__tickets

was changed to:

def calculate_total(self):
    return self.__movie.calculate_price() * self.__tickets

The multiplication operator * correctly calculates the total ticket cost.

Step 8: Test the Fix

After applying the fix, the program was run again.

Avatar was selected and three tickets were booked.

The program correctly calculated:

₹300 × 3 = ₹900

The final output was:

===== BOOKING SUCCESSFUL =====
Customer: as
Movie: Avatar
Tickets: 3
Total Amount: ₹900

This confirmed that the bug had been successfully fixed.

6. Screenshots

Screenshots were captured during the debugging process as evidence.

### Screenshot 1: Identifying the Incorrect Output

The booking system displayed an incorrect total amount for 3 Avatar tickets.

![Screenshot 1](screenshots/1.png)

### Screenshot 2: Locating the Calculation Error

The error was found in `calculate_total()` because the ticket price was added to the number of tickets instead of being multiplied.

![Screenshot 2](screenshots/2.png)

### Screenshot 3: Debugging the Calculation

The debugger was used to stop at the calculation statement and inspect the program execution.

![Screenshot 3](screenshots/3.png)

### Screenshot 4: Inspecting Variables

The debugger confirmed that the selected movie was Avatar and the number of tickets was 3.

![Screenshot 4](screenshots/4.png)

### Screenshot 5: Verifying the Corrected Output

After correcting the calculation, the system correctly displayed the total amount as ₹900 for 3 Avatar tickets.

![Screenshot 5](screenshots/5.png)