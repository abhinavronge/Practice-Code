name = 'Abhinav'
if len(name) < 3:
    print('The name should be at least 3 characters long!')
    if len(name) == 1:
        print(f'You entered only 1 character')
    else:
        print(f'You entered {len(name)} characters only')
elif len(name) > 50:
    print('The name should be of max 50 characters!')
    print(f'You entered {len(name)} characters ')

else:
    print('The name looks good!')
