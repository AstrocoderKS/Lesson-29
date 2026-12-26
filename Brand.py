class BMW():
    def vehicle(self):
        print("BMW is a car brand.")
    def country(self):
        print("BMW is from Germany.")
    def foundation(self):
        print("BMW was founded in 1916.")

class Ferrari():
    def vehicle(self):
        print("Ferrari is a car brand.")
    def country(self):
        print("Ferrari is from Italy.")
    def foundation(self):
        print("Ferrari was founded in 1929.")

Obj1 = BMW()
Obj2 = Ferrari()
for Brand in (Obj1, Obj2):
    Brand.vehicle()
    Brand.country()
    Brand.foundation()