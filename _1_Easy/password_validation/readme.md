
# ⚡ Electricity Bill Calculator

## 📌 Project Overview

The Electricity Bill Calculator is a Python-based command-line application that calculates a customer's electricity bill using a progressive slab-based tariff system.

The program calculates electricity consumption charges, applies a 5% surcharge on consumption charges, adds fixed charges, and generates a detailed electricity bill.

This project demonstrates the practical application of Python programming fundamentals to a real-world billing problem.

## 🎯 Project Objectives

- Apply Python programming concepts to a practical problem.
- Understand progressive slab-based billing systems.
- Implement input validation and conditional logic.
- Improve code readability and maintainability.
- Understand modular programming using functions.

## ✨ Features

- Accepts customer name and consumer number.
- Accepts electricity consumption in units.
- Calculates charges using progressive tariff slabs.
- Applies a 5% surcharge on consumption charges.
- Includes fixed charges of Rs. 30.
- Handles invalid and non-integer consumption inputs.
- Generates a detailed and formatted electricity bill.
- Uses reusable functions for billing operations.
- Requires no external Python libraries.

## 📊 Electricity Tariff Structure

| Units Consumed | Rate per Unit |
|----------------|---------------|
| First 50 units | Rs. 1.50 |
| Next 50 units (51-100) | Rs. 2.50 |
| Next 100 units (101-200) | Rs. 4.00 |
| Above 200 units | Rs. 6.00 |

### Additional Charges

| Charge Type | Value |
|-------------|-------|
| Surcharge | 5% of consumption charges |
| Fixed Charges | Rs. 30 per bill |

The tariff system follows progressive billing, meaning that each portion of electricity consumption is charged according to its respective tariff slab.

## 🧮 Bill Calculation Formula

```text
Additional Charges = Consumption Charges × 0.05

Total Bill Amount = Consumption Charges
                  + Additional Charges
                  + Fixed Charges
```

## ⚙️ How It Works

1. Collect customer information.
2. Accept electricity consumption in units.
3. Validate the input.
4. Calculate charges based on progressive tariff slabs.
5. Calculate the 5% surcharge.
6. Add fixed charges.
7. Calculate the total bill amount.
8. Display the formatted electricity bill.

## 💡 Example Calculation

Suppose a customer consumes 150 units.

| Description | Calculation | Amount |
|-------------|-------------|--------|
| First 50 units | 50 × 1.50 | Rs. 75.00 |
| Next 50 units | 50 × 2.50 | Rs. 125.00 |
| Remaining 50 units | 50 × 4.00 | Rs. 200.00 |
| Consumption Charges | 75 + 125 + 200 | Rs. 400.00 |
| Additional Charges | 400 × 0.05 | Rs. 20.00 |
| Fixed Charges | 30 | Rs. 30.00 |
| **Total Bill Amount** | **400 + 20 + 30** | **Rs. 450.00** |

## 🖥️ Sample Input

```text
Enter name of the customer: Balaji
Enter consumer number: 1001
Enter the number of units consumed: 150
```

## 📄 Sample Output

```text
========== POWER CONSUMPTION BILL ==========
Customer Name         : Balaji
Consumer Number       : 1001
Units Consumed        : 150
Consumption Charges   : Rs. 400.00
Additional Charges    : Rs. 20.00
Fixed Charges         : Rs. 30.00
--------------------------------------------
Total Bill Amount     : Rs. 450.00
============================================
```

## 🧪 Test Cases

| Units Consumed | Expected Bill Amount |
|----------------|----------------------|
| 25 | Rs. 69.38 |
| 50 | Rs. 108.75 |
| 75 | Rs. 174.38 |
| 100 | Rs. 240.00 |
| 150 | Rs. 450.00 |
| 200 | Rs. 660.00 |
| 250 | Rs. 975.00 |
| 0 | Invalid Input |
| -10 | Invalid Input |
| abc | Invalid Input |

## 🛠️ Technologies Used

- Python 3
- Visual Studio Code
- Git
- GitHub

## 📁 Project Structure

```text
Electricity-Bill-Calculator/
│
├── main.py
└── README.md
```

## 🚀 How to Run the Project

### Prerequisites

- Python 3 installed on your system.
- Visual Studio Code or any Python-supported code editor.

### Execution Steps

1. Download or clone the repository.
2. Open the project folder in VS Code.
3. Open the integrated terminal.
4. Execute the following command:

```bash
python main.py
```

5. Enter the requested customer details.
6. View the generated electricity bill.

## 📚 Python Concepts Implemented

- Variables and constants
- Data types
- User input and output
- Type conversion
- Arithmetic operators
- Comparison operators
- Conditional statements
- Functions
- Function parameters and return values
- Exception handling
- Input validation
- F-strings and string formatting
- Python naming conventions
- Main function and entry point

## 🏗️ Programming Principles Applied

- DRY (Don't Repeat Yourself)
- Separation of Concerns
- Modular Programming
- Code Reusability
- Readability and Maintainability
- Early Input Validation

## ⏱️ Time and Space Complexity

| Complexity | Value |
|------------|-------|
| Time Complexity | O(1) |
| Auxiliary Space Complexity | O(1) |

The billing algorithm performs a fixed number of tariff comparisons and arithmetic operations, regardless of the number of units consumed.

## 🔮 Future Enhancements

- Store customer information in a SQL database.
- Maintain electricity billing history.
- Generate downloadable PDF bills.
- Implement customer registration and authentication.
- Analyze monthly electricity consumption using Pandas.
- Create electricity consumption visualizations.
- Forecast future electricity consumption.
- Develop a web-based billing application.
- Implement automated unit testing.

## 📝 Disclaimer

This project is developed for educational purposes. The tariff rates and surcharge rules are predefined for demonstration and do not necessarily represent actual electricity provider tariffs.

## 👨‍💻 Author

**Macharla Venkata Siva Balaji**

- BTech Computer Science Student
- Data Science Aspirant
- Python and SQL Enthusiast

---

This project is part of my Python learning journey, where I apply programming fundamentals to practical real-world problems.
