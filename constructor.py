class Person:

    def __init__(self, name):
        self.name = name

    def talk(self):
        print(self.name, "is a talkative person")


person1 = Person("David")

person1.talk()
    