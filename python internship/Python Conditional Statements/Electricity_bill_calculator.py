electricity_unit_price = 11
units_consumed = float(input("Enter the number of electricity units consumed: "))
if units_consumed < 0:
    print("Invalid input. Please enter a non-negative value for units consumed.")
else:
    total_bill = units_consumed * electricity_unit_price
    print(f"Total electricity bill: {total_bill:.2f}")
