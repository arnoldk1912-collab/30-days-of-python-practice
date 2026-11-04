# In Python, a function is exactly that: a named block of code that performs one specific
# You define it once, and then you can "call" (use) it as many times as you want without re-writing the code.


# In Python, we define a function using the def keyword, followed by the name of 
# the function, parentheses (), and a colon :
# Everything inside the function must be indented.

# the three pillars of basic functions:
     # 1. Defining (using def).
     # 2. Input (using parameters/arguments).
     # 3. Output (using return).

# 1. Defining the function
def greet():
    print('Good morning!,' + 'Good afternoon!,' +
          'Good evening!,' + 'Good night!')

greet()


# 2 Passing arguments (inputs)   
def open_kitchen(chef_name):
    
    print("Hello, " + chef_name + "!")
    print("The kitchen is open.")
    print("Waiting for orders...")
    
open_kitchen('Reze')
open_kitchen('Denji')


# So far, your function has been "doing" something (printing). 
# But functions can also "return" a result that you can store in a variable and use later. 
# For example, if you have a function that calculates the price of an order,
# you want it to give back the total, not just print it.

# 3. Returning Values (Outputs)

def calculate_total(price, tax):
    return price + tax

my_bill = calculate_total(100, 10)
print(my_bill)
    