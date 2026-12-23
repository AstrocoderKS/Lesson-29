from abc import ABC, abstractmethod

class Animal(ABC):
    def move(self):
        pass

class Parrot(Animal):
    def move(self):
        print("I can mimic humans. SQUAWK!")


class Ocelot(Animal):
    def move(self):
        print("I look like leopards and cheetahs. But I am different.")


class Tiger(Animal):
    def move(self):
        print("I can't roar the loudest. I am very good at hunting.")

P = Parrot()
O = Ocelot()
T = Tiger()

P.move()
O.move()
T.move()