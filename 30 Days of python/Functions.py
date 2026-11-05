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
 
# Discount Machine
def final_price(price, discount):
    return price * discount

print(final_price(50, 0.8))
print(final_price(100, 0.7))
print(final_price(1115, 0.95)) 

# print(price) "private" variables, 
# if i try to run it will show NameERROR: name 'price' is not defined. Did you mean: 'print'?
# Variables created inside a function (like price or discount) don't exist outside of it.
# They are "private" to the function. 

def convert_currency(amount, exchange_rate):
    return amount * exchange_rate

# 1 🇺🇸 usd 🟰  3.67 aed 🇦🇪
print(convert_currency(100, 3.67))
print(convert_currency(100, 25.75))

# You've now covered:
# ----1. Defining functions.
# ----2. Passing arguments.
# ----3. Returning values.
# ----4. Making functions generic (flexible).
# ----5. Understanding local scope (the "private" nature of function variables).

 