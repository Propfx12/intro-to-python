# def
def greet():
   print("Hello Prosper")

greet()      

# return
def add():
   return 4 * 4
result = add()
print(result)

x = add()
y = x + 4
print(y)

# combining both the def and return together
def add_number(a, b):
   return a + b
result = add_number(5, 3)
print(result)

#  Using Function and if elif else statement give the student score from 70/20

def check_scores(score):
   if score >= 70:
      return "Excellent"
   elif score >= 50:
      return "Good"
   else:
      return "Fail"
print(check_scores(12))      

#  Function is a reusable block of code that perform task when called

def add(a, b):
   return a + b

print(add(4, 4))