try:
    ports = int(input("numbers of ports: "))
except ValueError:
    print("Please type a whole number")
else:
    print("Ports:", ports)