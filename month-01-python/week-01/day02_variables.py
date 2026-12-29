name = input("Enter your name: ")
current_ctc_text = input("Enter sample current CTC in LPA: ")
print(f"Before conversion, type is: {type(current_ctc_text)}")

current_ctc = float(current_ctc_text)
hike_percent = float(input("Enter expected hike %: "))

new_ctc = current_ctc * (1 + hike_percent / 100)
new_monthly = new_ctc * 100000 / 12

print(f"{name}, after a {hike_percent}% hike:")
print(f"New CTC: {new_ctc:.2f} LPA")
print(f"Approx monthly CTC: Rs {new_monthly:,.2f}")