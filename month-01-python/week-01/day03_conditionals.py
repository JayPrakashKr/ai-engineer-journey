sample_amount = float(input("Enter amount for transaction : "))
isVerified = True

if sample_amount >= 10000 and isVerified:
    category = "Large"
elif sample_amount >= 1000:
    category = "Medium"
elif sample_amount > 0:
    category = "Small"
else:
    category = "Invalid"

print(f"Amount Rs {sample_amount:,.2f} is {category} category")