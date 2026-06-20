class Person:

    def __init__(self, name):
        self.name = name

    def talk(self):
        print(f"Hey I can talk!\nMy name is {self.name}")


a1 = Person("John Smith")

a1.talk()
