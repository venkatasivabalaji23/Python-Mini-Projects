
# ⚡ Electricity Bill Calculator

## 📌 Project Overview

The Electricity Bill Calculator is a beginner-friendly Python project that calculates a customer's electricity bill based on the number of units consumed.

The program uses a progressive slab-based tariff system, additional charges, and fixed charges to calculate the total bill amount.

## 🎯 Project Objectives

- Understand and implement conditional statements in Python.
- Perform arithmetic calculations based on user input.
- Understand progressive slab-based billing systems.
- Apply Python programming fundamentals to a real-world problem.

## ✨ Features

- Accepts customer name and consumer number.
- Accepts the number of electricity units consumed.
- Calculates electricity charges using different tariff slabs.
- Includes additional charges and fixed charges.
- Detects zero and negative unit consumption as invalid.
- Displays a detailed electricity consumption bill.

## 📊 Electricity Tariff Structure

| Units Consumed | Charge per Unit |
|----------------|-----------------|
| 1 - 50 units | Rs. 1.50 |
| 51 - 100 units | Rs. 2.50 |
| 101 - 200 units | Rs. 4.00 |
| Above 200 units | Rs. 6.00 |

### Additional Charges

- Additional charge: Rs. 0.05 per unit consumed.
- Fixed charge: Rs. 30 per bill.

## 🧮 Bill Calculation Formula

```text
Additional Charges = Units Consumed × 0.05

Total Bill Amount = Consumption Charges
                  + Additional Charges
                  + Fixed Charges
```

## ⚙️ How It Works

1. Collect customer details.
2. Accept the number of units consumed.
3. Calculate additional charges.
4. Determine the applicable electricity tariff slabs.
5. Calculate the total consumption charges.
6. Add fixed and additional charges.
7. Display the final electricity bill.

## 💡 Example Calculation

Suppose a customer consumes 150 units.

| Description | Calculation | Amount |
|-------------|-------------|--------|
| First 50 units | 50 × 1.50 | Rs. 75 |
| Next 50 units | 50 × 2.50 | Rs. 125 |
| Remaining 50 units | 50 × 4.00 | Rs. 200 |
| Consumption Charges | 75 + 125 + 200 | Rs. 400 |
| Additional Charges | 150 × 0.05 | Rs. 7.50 |
| Fixed Charges | 30 | Rs. 30 |
| **Total Bill** | **400 + 7.50 + 30** | **Rs. 437.50** |

## 🖥️ Sample Input and Output

### Input

```text
Enter name of the customer: Balaji
Enter consumer number: 1001
Enter the number of units consumed: 150
```

### Output

```text
Power Consumption Bill
Customer Name: Balaji
Consumer Number: 1001
Units Consumed: 150
Additional Charges: Rs. 7.5
Fixed Charges: Rs. 30
Charges for Consumption: Rs. 400.0
Bill Amount: Rs. 437.5
```

## 🛠️ Technologies Used

- Python 3
- Visual Studio Code
- Git and GitHub

## 📁 Project Structure

```text
Electricity-Bill-Calculator/
│
├── main.py
└── README.md
```

## 🚀 How to Run the Project

### Prerequisites

- Python 3 installed on your computer.
- A code editor such as Visual Studio Code.

### Steps

1. Download or clone the repository.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python main.py
```

5. Enter the requested customer details to generate the electricity bill.

## 📚 Python Concepts Used

- Variables and data types
- User input and output
- Type conversion
- Arithmetic operators
- Logical and comparison operators
- Conditional statements (if, elif, else)
- Basic input validation

## 🔮 Future Improvements

- Implement functions for reusable billing logic.
- Add exception handling for invalid inputs.
- Format monetary values to two decimal places.
- Store customer details and billing history in a database.
- Generate downloadable electricity bills.
- Develop a graphical user interface (GUI).
- Perform electricity consumption analysis using Pandas.
- Visualize monthly electricity consumption patterns.

## 📝 Disclaimer

This project is developed for educational purposes.
The electricity tariff rates used in this project are predefined and do not necessarily represent actual electricity provider tariffs.

## 👨‍💻 Author

**Macharla Venkata Siva Balaji**

- BTech Computer Science Student
- Data Science Aspirant
- Passionate about Python, SQL and real-world problem-solving.

---

⭐ This project is part of my Python learning journey, where I apply programming fundamentals to practical real-world problems.
