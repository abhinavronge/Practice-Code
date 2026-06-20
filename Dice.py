import random


# Code 1


class Dice:

    def roll(self):
        op = []
        for x in range(1, 7):
            for y in range(1, 7):
                single_op = (x, y)
                op.append(single_op)

        return tuple(op)


print(random.choice(Dice().roll()))


# Code 2

class Dice:

    def roll(self):
        first = random.randint(1, 7)
        second = random.randint(1, 7)
        return first, second


dice = Dice()
print(dice.roll())
