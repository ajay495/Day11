def calculate_bill(units, rate=8):
    total_bill = units * rate
    return total_bill

units = int(input("Enter units consumed: "))

bill = calculate_bill(units)
print("Total Electricity Bill = ₹", bill)

bill = calculate_bill(units,10)
print("Total Electricity Bill = ₹", bill)