bill = 85.00
tip_rate = 0.18
people = 4

tip = bill * tip_rate
total = bill + tip
per_person = total / people

print("Bill Amount: $", bill)
print("Tip Amount: $", round(tip, 2))
print("Total Bill: $", round(total, 2))
print("Each Person Pays: $", round(per_person, 2))