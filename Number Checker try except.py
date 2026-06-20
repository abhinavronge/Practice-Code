def start():
    user_input = input("Enter Something:")

    try:
        float(user_input)
        print(user_input, "is a number")
      
    except:
        print(user_input, "is not a number")

    start()
    
  
start()
