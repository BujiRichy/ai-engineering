budget= 60

number = int(input("Number of cameras: "))
watts = float(input("Watts per camera: "))

total = number * watts
print("Total power:", total)

def calculate_spare_power(budget,total,):
        return budget - total


spare = calculate_spare_power(budget, total)
print("Spare Power:", spare)