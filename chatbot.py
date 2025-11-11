recent_orders = {
    101: {"Status": "Delivered", "eta": "Delivered 2 days ago"},
    102: {"Status": "Delivered", "eta": "Delivered 6 hours ago"},
    103: {"Status": "Out for delivery", "eta": "Arriving in 20 minutes"},
}

print ("Welcome to the Food Delivery Support Chatbot!")
name = input("What is your name? ")
age = input ("Hello " + name + ", how old are you? ")
print ("Welcome " + name + "! " + "How can I help you today?")

print("\n Here are your 3 most recent orders:")
print("Order #101 — Status: " + recent_orders[101]["Status"] + " — " + recent_orders[101]["eta"])
print("Order #102 — Status: " + recent_orders[102]["Status"] + " — " + recent_orders[102]["eta"])
print("Order #103 — Status: " + recent_orders[103]["Status"] + " — " + recent_orders[103]["eta"])

while True:
    order_number = int(input("Please enter your order number: "))
    if order_number in recent_orders:
        break  
    else:
        print("Sorry, we could not find that order number. Please try again.")


while True:
    print("\n Please choose from the options below:")
    print("1. My food has not arrived")
    print("2. I'm missing items in my order")
    print("3. I received the wrong order")
    print("4. I want to cancel my order")
    print("5. Exit the Support Chatbot")

    user_selection = int(input("Selection: "))

    if user_selection == 1:
        if recent_orders[order_number]["Status"] == "Delivered":
            print("Your order was marked as delivered.")
            print("If you did not receive your order, we will contact the restaurant and driver to investigate.")
        elif recent_orders[order_number]["Status"] == "Out for delivery":
            print("Your order is currently out for delivery.")
            print("ETA: " + recent_orders[order_number]["eta"])
            print("If it does not arrive soon, we will follow up with the driver.")
        else:
            print("We are checking with the restaurant. Please wait while we get more info.")
        break
    elif user_selection == 2:
        print("We will report the missing items to the restaurant and arrange a partial refund.")
        break
    elif user_selection == 3:
        print("We will notify the restaurant and help you get the correct order or arrange a refund.")
        break
    elif user_selection == 4:
        if recent_orders[order_number]["Status"] == "Delivered":
            print("Sorry, your order was already delivered! It cannot be cancelled.")
        else:
            print("Your order has been cancelled. A refund will be processed shortly.")
        break
    elif user_selection == 5:
        print("Thank you for using the Food Delivery Support! Goodbye!")
        break
    else:
        print("Invalid Option! Please try again.")