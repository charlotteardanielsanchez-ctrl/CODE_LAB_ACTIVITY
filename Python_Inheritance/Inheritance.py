# 1. SINGLE INHERITANCE
class Person:
    def greet(self):
        print("Hello, I'm Alex Parker, nice to meet you!")

class Student(Person):
    def study(self):
        print("I'm studying algorithms with Professor Nguyen.")


# 2. MULTIPLE INHERITANCE
class Athlete:
    def __init__(self, sport):
        self.sport = sport

class Artist:
    def __init__(self, art_type):
        self.art_type = art_type

class MultiTalented(Athlete, Artist):
    def __init__(self, sport, art_type):
        Athlete.__init__(self, sport)
        Artist.__init__(self, art_type)

    def show_talents(self):
        print(f"Hi, I'm Jordan Lee, I play {self.sport} and create {self.art_type} pieces.")


# 3. MULTILEVEL INHERITANCE
class Employee:
    def work(self):
        print("I am Maria, an employee processing reports and coordinating tasks.")

class Manager(Employee):
    def manage(self):
        print("I manage a team of engineers and designers to deliver projects.")

class Director(Manager):
    def lead(self):
        print("As Director, I lead company strategy and mentor senior staff.")


# 4. HIERARCHICAL INHERITANCE
class Vehicle:
    def move(self):
        print("The vehicle zips along the road, owner: Sam.")

class Car(Vehicle):
    def honk(self):
        print("Car is honking: Beep! This is Mia's car.")

class Bike(Vehicle):
    def ring_bell(self):
        print("Bike bell rings: Ding ding! Owned by Leo.")


# 5. HYBRID INHERITANCE
class Teacher(Person):
    def teach(self):
        print("I am teaching students about OOP, says Professor Chen.")

class TeachingAssistant(Student, Teacher):
    def assist(self):
        print("I assist with labs and grading, I'm Riley.")


# TESTING THE PROGRAM
print("---- Single Inheritance ----")
s = Student()
s.greet()
s.study()

print("\n---- Multiple Inheritance ----")
m = MultiTalented("Basketball", "Painting")
m.show_talents()

print("\n---- Multilevel Inheritance ----")
d = Director()
d.work()
d.manage()
d.lead()

print("\n---- Hierarchical Inheritance ----")
c = Car()
c.move()
c.honk()

b = Bike()
b.move()
b.ring_bell()

print("\n---- Hybrid Inheritance ----")
ta = TeachingAssistant()
ta.greet()
ta.study()
ta.teach()
ta.assist()
