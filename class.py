# 1. Define a class Person with attributes name and age. Create an instance of this class and print its attributes.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

person1 = Person("Alice", 25)

print("Name:", person1.name)
print("Age:", person1.age)

# 2. Problem: Write a Python class named BankAccount with attributes like account_number, balance, and customer_name, and methods like deposit, withdraw, and check_balance.
class BankAccount:
    def __init__(self, account_number, customer_name, balance=0):
        self.account_number = account_number
        self.customer_name = customer_name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New balance: {self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance!")
        elif amount <= 0:
            print("Withdraw amount must be positive.")
        else:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance: {self.balance}")

    def check_balance(self):
        print(f"Current balance: {self.balance}")

account = BankAccount("12345", "Alice", 1000)

account.check_balance()
account.deposit(500)
account.withdraw(200)
account.withdraw(1500)

# 3. Create a class Book with a class method from_string() that creates a Book instance from a string. And print both attributes of the class
#
#       book = Book.from_string("Python Programming, John Doe")
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    @classmethod
    def from_string(cls, book_str):
        title, author = book_str.split(", ")
        return cls(title, author)

book = Book.from_string("Python Programming, John Doe")

print("Title:", book.title)
print("Author:", book.author)

# 4. Create a base class Animal with a method sound(). Create subclasses Dog and Cat that overrides the sound() method and call those methods.
class Animal:
    def sound(self):
        print("Some generic animal sound")

class Dog(Animal):
    def sound(self):
        print("Woof! Woof!")

class Cat(Animal):
    def sound(self):
        print("Meow! Meow!")

dog = Dog()
cat = Cat()
dog.sound()
cat.sound()

# 5. Write a code to perform multiple inheritance.
class Father:
    def skills(self):
        print("Father's skill: Programming")

class Mother:
    def skills(self):
        print("Mother's skill: Cooking")

class Child(Father, Mother):
    def skills(self):
        # Call skills from both parents
        Father.skills(self)
        Mother.skills(self)
        print("Child's skill: Painting")
child = Child()
child.skills()




