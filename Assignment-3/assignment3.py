print("Hello I am the college helper. Type Bye to stop")
while True:
    user_input=input("You: ")
    if user_input.lower()=="bye":
        print("Goodbye!")
        break
    elif user_input.lower()=="library":
        print("Library opening time:8:30 AM to 6 PM")
    elif user_input.lower()=="bus":
        print("for bus pass information,contact the college office.")
    else:
        print("I do not know,contact the office.")          