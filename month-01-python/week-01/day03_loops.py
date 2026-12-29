sample_amounts = [500, 7500, 25000, 1200, 300, 15000]

small_count = 0
medium_count = 0
large_count = 0

for amount in sample_amounts:
    if amount >= 10000:
        large_count += 1
    elif amount >= 1000:
        medium_count += 1
    else:
        small_count += 1

print(f"Small transactions: {small_count}")
print(f"Medium transactions: {medium_count}")
print(f"Large transactions: {large_count}")