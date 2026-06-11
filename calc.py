#Function block
def add(num1, num2):
  return num1 + num2
  
def sub(num1, num2):
  return num1 - num2
  
def multiply(num1, num2):
  return num1 * num2
  
def divide(num1, num2):
  return num1 / num2
  

#Input and greeting
print("Hello and welcome to my calculator, it does additon, subtraction, multiplication and division. It works like this: Number 1 (+/-/*/:) Number 2.")
try:
  num1 = float(input("Please Enter Number 1: "))
  num2 = float(input("Please Enter Number 2: "))
  operator=int(input("Please press 1 if you want to addition: \nPlease press 2 if you want to subtract: \nPlease press 3 if you want to multiply: \nPlease press 4 if you want to divide: \n"))
  


  #If logic block
  if operator == 1:
    print(add(num1, num2))
  elif operator ==2:
    print(sub(num1, num2))
  elif operator ==3:
    print(multiply(num1, num2))
  elif operator ==4:
    print(divide(num1, num2))
except ValueError:
    print("That was not a number!")
except ZeroDivisionError:
    print("Remeber dividing by 0 is not defined in maths:")

#Value Ouput Block based on error conditionals
if ValueError and ZeroDivisionError is False:
  resultprep = ("The answer is:")
  print(resultprep)
