# takes the subtotal and returns discount percentage
def get_camera_discount(subtotal):
    if subtotal >= 1000:
        return 10
    elif subtotal >= 500:
        return 5
    else:
        return 0



# numbers of cameras
def get_number():
    while True:
        n=int(input("Numbers of cameras: "))
        if n > 0:
            break
    return n

number = get_number()
print("Cameras:", number)


#price per camera
def get_price():
    x = float(input("price of cameras: "))
    return x
price = get_price()
print("Price:", price)


#subtotal,discount percentage,discount amount,total

subtotal = number * price 
percent = get_camera_discount(subtotal)
discount = subtotal * percent / 100
total = subtotal - discount

#print all
print("Subtotal:", subtotal)
print("Discount percentage:", discount)
print("Discount amount:", discount)
print("Total:", total)