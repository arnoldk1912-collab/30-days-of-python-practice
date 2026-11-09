# In Python, a function is exactly that: a named block of code that performs one specific
# You define it once, and then you can "call" (use) it as many times as you want without re-writing the code.


# In Python, we define a function using the def keyword, followed by the name of 
# the function, parentheses (), and a colon :
# Everything inside the function must be indented.

# the three pillars of basic functions:
     # 1. Defining (using def).
     # 2. Input (using parameters/arguments).
     # 3. Output (using return).

# 1. Defining & calling the function
def say_hello():
    print("Hello, Python learner!")

# Calling the function
say_hello()

# - def: The keyword tells Python you are defining a function.
# - say_hello: The name of your function (following standard snake_case naming rules).
# - (): Parentheses hold inputs (parameters), which we will cover later. 
#   Here, they are empty because the function takes no input.
# - : The colon marks the start of the function body block.
# - Indentation: All lines inside the function must be indented (typically 4 spaces).

def greet():
    print('Good morning!,' + 'Good afternoon!,' +
          'Good evening!,' + 'Good night!')

greet()


# 2. Parameters and Passing arguments (inputs) 
def greet_person(name):
    print("Hello, " + name + "!")

# Calling the function with an argument
greet_person("Alice")

# - name is the parameter (a placeholder variable inside the function).
# - "Alice" is the argument (the actual value passed in).

  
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

def add_numbers(a, b):
    return a + b

# Catching the returned value in a variable
result = add_numbers(10, 20)
print(result)  # Prints 30

# - return stops the function execution and sends the resulting value back to where
#  the function was called.
# - You can store that returned value in a variable (result = ...) and use it elsewhere 
# in your code.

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

def multiply_numbers(num1, num2):
    return num1 * num2
user_num1 = float(input('Enter your first number: '))
user_num2 = float(input("Enter your second number: "))

final_result = multiply_numbers(user_num1, user_num2)
print(final_result)

# Discount calculator
def calculate_discount_price(original_price, discount_price):
    return original_price * discount_price /100
original_price = float(input("Original price is: "))
discount_price = float(input("Discount price is: "))

final_price = calculate_discount_price(original_price, discount_price)
print('Sir, After discount your final price is' , final_price, '$')

def calculate_bill(meal_cost, tip_percentage):
    return (meal_cost + (meal_cost * tip_percentage /100))

meal_cost = float(input("Your meal cost is :"))
tip_percentage = float(input("Your Tip percentage is :"))

total_bill = calculate_bill(meal_cost, tip_percentage)
print('Sir your total bill amount is ', total_bill, '$')

# Concept 4: Default Parameters

def order_coffee(size, milk="Whole Milk"):
    print("Ordering a", size, "coffee with", milk)

# Call 1: Giving both arguments (overrides the default)
order_coffee("Large", "Oat Milk")

# Call 2: Giving only one argument (automatically uses the default "Whole Milk")
order_coffee("Medium")

def play_game(game_title, difficulty='Normal'):
    print('Playing game', game_title, 'difficulty level', difficulty)
    
play_game('COD')
play_game('God of war', 'Hard')

#  Shipping Calculator

def calculate_shipping_cost(item_weight, express_shipping=False):
    
    if express_shipping == True:
        return item_weight * 5 +15
    else:
        return item_weight * 5
    
    
result_standard = calculate_shipping_cost(10)
print('Standard shipping cost :', result_standard, '$')
result_express = calculate_shipping_cost(10, True)
print('Express shipping cost :', result_express, "$")


# In Python, if you have a mix of regular parameters and default parameters, 
# all regular parameters must come first, followed by the default parameters.

# You've now covered:
# ----1. Defining functions.
# ----2. Passing arguments.
# ----3. Returning values.
# ----4. Making functions generic (flexible).
# ----5. Understanding local scope (the "private" nature of function variables).
# ----6. Writing reusable, dynamic code
# ----7. Default Parameters
 