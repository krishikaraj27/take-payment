#define the manu of restaurant
menu = {
    'pizza': 40,
    'pasta': 50,
    'Burger': 100,
    'momoes': 180,
    'coffee': 80,

}
#greet
print("Welcome to PYTHON Restaurant")
print("Pizza: Rs40\npasta: Rs50\nBurger: Rs60\nmomes: Rs180\ncoffee: Rs80")

order_total = 0
#80+70 = 150

item_1 = input("Enter the name of item you want to order = ")
if item_1 in menu:
    order_total += menu[item_1] #0+50
    print(f"your item {item_1} has been added to your order")
else:
    print(f"Ordered item {item_1} is not avaialable yet!")
another_order = input("Do you want to add another item? (YES/NO) ")
if another_order == "YES":
    item_2 = input("Enter the name of second item = ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"item {item_2} has been added to order")
    else:
        print(f"Ordered item {item_2} is not avaialable!")
print(f"The total amount of items to pay is {order_total}")                    
