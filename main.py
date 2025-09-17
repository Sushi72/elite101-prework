print ("Welcome to the Psychic Chatbot!")
name = input("What is your name? ")
age = input ("Hello " + name + ", how old are you? ")
print ("Welcome " + name + "! " + "How can I help you today?")

print ("")
print ("Please choose from the options below:")
print ("1. Placeholder Option 1")
print ("2. Placeholder Option 2")
print ("3. Placeholder Option 3")
print ("4. Placeholder Option 4")
print ("5. Exit the Psychic Chatbot")

user_selection = int(input("Selection: "))
if user_selection == 5:
    print("Thank you for using the Psychic Chatbot! Goodbye!")
    quit()