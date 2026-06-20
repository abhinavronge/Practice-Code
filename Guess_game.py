i = 0
guess_count = 1
guess_limit = 3
while guess_count <= guess_limit:
    guess = int(input(f'Guess no:{guess_count}\nYour Guess: '))
    guess_count += 1
    if guess == i:
        print('You Won!')
        break
else:
    print('You failed!')
