def start():
    # input
    num = input("\nEnter your number\n ")

    try:
        float(num)
        print("User input is Number\nThe number is {}".format(num))
        # EndOfTheProgram

    except:
        # Output
        print("User input is string\nThe string is {}".format(num))
    # EndOfTheProgram
    print('--------------------------------')
    start()


start()
