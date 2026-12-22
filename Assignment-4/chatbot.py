while True:
    user=input("You: ")
    if user=="bye":
        print("Bot: Bye!")
        break
    elif user=="library":
        print("Bot: The library is open from 8:30 AM to 6 PM,Monday to Saturday.")
    elif user=="bus":  
        print("Bot:Apply for a bus pass at the Transport Office.") 
    else:
        print("Bot: I don't know.please contact the office.")       