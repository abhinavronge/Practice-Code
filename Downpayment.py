price = 1_000_000
good_credit = False

if good_credit:
    Down_payment = price * .1
else:
    Down_payment = price * .2
print(f'The Down payment is Rs.{Down_payment} ')
