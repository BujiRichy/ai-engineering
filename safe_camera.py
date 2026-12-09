while True:
    try:
        number = int(input("Number of Cameras: "))
    except ValueError:
        print("Please type a whole number")
    else:
        if number > 0:
            break
        print("Must be a whole number above 0")

print("Number of Cameras:", number)