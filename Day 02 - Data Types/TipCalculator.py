# Tip Calculator

print("WELCOME TO THE TIP CALCULATOR!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10, 12, or 15? "))
split = int(input("How many people to split the bill? "))
tipPecent= tip/100
totalBill = bill + (bill * tipPecent)  
billPerPerson = totalBill / split
print("\n" + "="*50)
print(f"The final amount per person is: ${billPerPerson:.2f}")

#"The final amount per person is: $1.4e+-02"  scientific notation for large/small numbers, :.2f formats the float to 2 decimal places