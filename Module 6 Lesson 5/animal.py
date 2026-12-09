from abc import ABC, abstractmethod

class Animal(ABC):

    def move(self):
        pass


class Humans(Animal):

    def move(self):
        print("I camn walk and run")

class Snake(Animal):

    def move(self):
        print(" I can crawl ")


class Dog(Animal):

    def move(self):
        print(" I can bark")


class lion(Animal):

    def move(self):
        print("I can roar")


# Driver code:

R = Humans()
R.move()

K = Snake()
K.move()

R = Dog()
R.move()

K = lion()
K.move()


