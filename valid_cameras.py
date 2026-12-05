def get_number():
    while True:
        n = int(input("Number of cameras: "))
        if n > 0:
            break
    return n


number = get_number()
print("Cameras:", number)
