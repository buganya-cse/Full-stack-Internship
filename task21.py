principal = float(input("Principal Amount: "))
rate = float(input("Interest Rate (%): "))
time = float(input("Time (Years): "))

amount = principal * (1 + rate / 100) ** time

compound_interest = amount - principal

print("Total Amount =", round(amount, 2))
print("Compound Interest =", round(compound_interest, 2))