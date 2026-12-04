bill = float(input("Bill amount: "))
percent = float(input("Tip percentage: "))

def calculate_tip(bill, percent) :
        return bill * percent / 100

tip = calculate_tip(bill, percent)
total = bill + tip
print("Tip:", tip)
print("Total:", total)