names = ["Dome", "Bullet", "Fisheye"]

for name in names:
    print("Camera Name:", name)

def get_number():
    while True:
        n = int(input("Numbers of Cameras: "))
        if n > 0:
            break
    return n
number = get_number()
print("Number of Camera:", number)

# tip calculation

bill = float(input("Bill amount: "))
percent = float(input("Tip percentage: "))

def calculate_tip(bill, percent):
        return bill * percent / 100

tip = calculate_tip(bill, percent)
total = bill + tip
print("Tip:", tip)
print("Total:", total)