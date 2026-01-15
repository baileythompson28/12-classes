# object oriented programming (OOP)
# OOP allows you to combine attributes and methods into an object to represent real world things

# Object - a bundle of related attributes and methods
# Class - a class is a blueprint for creating objects
# An object is an instance of a class

class Car:
    # first we need a CONSTRUCTOR
    # a constructor is what is called when we first create and object from our class
    # used to initialize any necessary vallues
    def __init__(self, model, year, color, for_sale):
        # "self" refers to the current instance of the object being created
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale
    
    # methods for the class
    def drive(self): # if you wish to access instance values, pass in self
        print(f"You drive the {self.color} {self.model}")

    def stop(self): # if you wish to access instance values, pass in self
        print(f"You stop the {self.color} {self.model}")

    def desribe(self): # if you wish to access instance values, pass in self
        print(f"{self.year }{self.color} {self.model}")
