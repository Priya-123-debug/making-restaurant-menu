#building a restaurant 
menu={
    "coffee":2,
    "pasta":3,
    "pizza":5,
    "burger":6,
    "chicken":10,

}
print(
    """
welcome to supriya restaurant .please order food!
coffee:$2
pasta:$3
pizza:$5
burger:$6
chicken:$10
"""
)
total_price=0
t=True
while(t):
    item1=input("enter the name of item you want to order")
    if item1 in menu:
        total_price += menu[item1]
        print(f"You ordered {item1}. Your total order is ${total_price}")

        another_order = input("Do you want to add another item? (yes/no): ").lower()

    if another_order == "no":
        t = False

    else:
        print("Invalid item. Please order something from the menu.")
    
print("come back again i hope you like it ")