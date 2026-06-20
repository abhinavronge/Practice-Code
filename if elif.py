# Alan's Toolkit for conversions
import sys


def start():
    op = (input
          ("\nPlease input what operation you wish to perform.\n1 for Fahrenheit to Celsius\n2 for meters to "
           "centimetres\n3 for megabytes to gigabytes\n"))
    if op == '1':
        ftoc()

    elif op == '2':
        mtocm()

    elif op == '3':
        mbtogb()

    else:
        print("\nSorry, that was an invalid command!\n------------------------------------------------")
        start()


def ftoc():
    print('Enter the value')
    F = float(input('Fahrenheit= '))
    C = (F - 32) * 5 / 9
    print('Celcius=', C)
    run()


def mtocm():
    print('Enter the value')
    M = float(input('meters= '))
    float(M)
    CM = M * 100
    print('centimeters=', CM)
    run()


def mbtogb():
    print('Enter the value')
    MB = float(input('megabytes= '))
    GB = MB / 1000
    print('gigabytes=', GB)
    run()


def run():
    f = input(
        '\nProgram Ended!\nPress Enter to kill the program\nOR\nTo Run again press '
        'Spacebar+Enter\n------------------------------------------------')
    if f == ' ':
        start()
    else:
        sys.exit()


start()
