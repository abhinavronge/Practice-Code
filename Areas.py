import math


class Area:

    def circle(self, radius: int | float):
        return round(math.pi * radius ** 2, 2)

    def rectangle(self, side_a: int | float, side_b: int | float):
        return round(2 * (side_a + side_b), 2)

    def square(self, side: int | float):
        return round(side ** 2, 2)

    def trapezium(self, parallel_side_a: int | float, parallel_side_b: int | float, height: int | float):
        return round(((parallel_side_a + parallel_side_b) / 2) * height, 2)
