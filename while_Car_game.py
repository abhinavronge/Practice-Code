started = False
while True:
    car_switch = input('> ').lower()
    if car_switch == 'start':
        if not started:
            print('Car started...Ready to go..')
            started = True
        elif started:
            print('Car is already started!')
    elif car_switch == 'stop':
        if started:
            print('Car stopped!')
            started = False
        elif not started:
            print('The Car is already stopped!')
    elif car_switch == "help":
        print("""
start - to start the car
stop - to stop the car
quit - to exit the game
""")
    elif car_switch == 'quit':
        break
    else:
        print("Hey..I don't understand that")
