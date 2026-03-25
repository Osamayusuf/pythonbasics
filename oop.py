class Car:
  #constructor
  def __init__(self,brand,color):
      self.brand = brand
      self.color = color
  # method
  def drive(self):
    print(self.brand,f"is my dream car and  {self.color} in color ")

# create object
Car1=Car("lexus","white")
Car2=Car("nissan","brown")
Car3=Car("toyota","blue")
Car4=Car("g wagon","green")
Car5=Car("land cruiser","orange")
Car1.drive()
Car2.drive()
Car3.drive()
Car4.drive()
Car5.drive()


class Fruits:
    def __init__(self, type, color, price):
        self.type = type
        self.color = color
        self.price = price

    def display(self):
        print(f"{self.type}  {self.color} in color and costs {self.price} dollars")

# create object
fruits1 = Fruits("mango", "yellow", 2)
fruits2 = Fruits("lemon", "green", 3)
fruits3 = Fruits("banana", "yellow", 8)
fruits4= Fruits("watermelon", "light green", 6)
fruits5= Fruits("beatroot", "red", 7)
fruits1.display()
fruits2.display()
fruits3.display()
fruits4.display()
fruits5.display()

