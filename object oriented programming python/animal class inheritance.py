# class Animal():
#     def sound(self,name):
#         self.name=name
#         print(f"{name} sound")
# class   Dog(Animal):
#     pass


# obj =Dog()
# obj.name="Dog"
# obj.sound("Dog")
class Vehicle():
    def name(self,name):
        self.name=name
        print(f"{name} name")
    def speed(self,speed):
        self.speed=speed
        print(f"{speed} speed")
    def color(self, color):
        self.color=color
        print(f"{color} color")
class Car(Vehicle):
    pass
obj=Car()
obj.name("mercedes")
obj.speed("200km/sec")
obj.color("black")
        