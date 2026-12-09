while True:
    try:
        price = float(input("Price of Camera: "))
    
    except ValueError:
        print("Price must be a number")
    else:
        if price > 0:
            break
        print("Price must be above 0")

print("Price of Cameras:", price)


