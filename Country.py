class Nepal():
    def capital(self):
        print("The capital of Nepal is Kathmandu.")
    def language(self):
        print("Nepali is the official language of Nepal.")
    def celebrity(self):
        print("A renowned celebrity from Nepal is mountaineer Tenzing Norgay.")

class Algeria():
    def capital(self):
        print("The capital of Algeria is Algiers.")
    def language(self):
        print("Arabic is the official language of Algeria.")
    def celebrity(self):
        print("A renowned celebrity from Algeria is french football legend Zinedine Zidane.")

Obj1 = Nepal()
Obj2 = Algeria()
for Country in (Obj1, Obj2):
    Country.capital()
    Country.language()
    Country.celebrity()