# Class is a blueprint used to create objects

class Phone:
    def call(self):
        print("Making a call")

# Object Created
my_phone = Phone()

# Use it
my_phone.call()



class Customer:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
    def show_balance(self):
        print(self.name, "has", self.balance)
customer1 = Customer("Prosper", 10000)
customer1.show_balance()    

 
        