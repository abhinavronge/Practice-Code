import sys


def start():
    input('Congratulations!\nPress Enter to kill the program.')
    sys.exit()


def process():
    i = 1
    while i <= 3:
        print('Pragram No.', i)
        if 4 - i == 1:
            v = input('Type ABCD  ({} Attempt left)\n'.format(4 - i))
        else:
            v = input('Type ABCD  ({} Attempts left)\n'.format(4 - i))
        if v.upper() == 'ABCD':
            start()
        else:
            i += 1


process()

input('Your phone is locked!\nPress Enter to kill the program.')
sys.exit()
