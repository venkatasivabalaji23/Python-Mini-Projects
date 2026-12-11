# taking inputs from the user
name = input("Enter name of the customer: ")
consumer_number = input("Enter consumer number: ")  
units = int(input("Enter the number of units consumed: "))
additionalCharge = 0.05 
fixed_charges = 30  # fixed charges for the bill

#display the bill details
print("-"*20,"Power Consumption Bill Details","-"*20)
print("Customer Name    : ", name)
print("Consumer Number  : ", consumer_number)
print("Units Consumed   : ", units)
print("Fixed Charges    : Rs.", fixed_charges)

if units <=0:
    print("Invalid number of units. Please enter a positive value.")
    quit()
if units > 0 and units <= 50:
    charges_for_consumption  = units * 1.50
elif units <= 100:
    charges_for_consumption = (50 * 1.50) + ((units - 50) * 2.50)
elif units <= 200:
    charges_for_consumption = (50 * 1.50) + (50 * 2.50) + ((units - 100) * 4.00)
elif units > 200:
    charges_for_consumption = (50 * 1.50) + (50 * 2.50) + (100 * 4.00) + ((units - 200) * 6.00)

print("-"*20,"Display Bill Details","-"*20)
bill_amount = fixed_charges + additionalCharge*charges_for_consumption + charges_for_consumption
print("Charges for Consumption : Rs.", charges_for_consumption)
print("Additional Charges      : Rs.", additionalCharge*charges_for_consumption)
print("Bill Amount             : Rs.", round(bill_amount, 2))

