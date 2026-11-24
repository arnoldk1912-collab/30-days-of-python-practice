# Topics covered so far:
# ----1. Defining functions.
# ----2. Passing arguments.
# ----3. Returning values.
# ----4. Making functions generic (flexible).
# ----5. Understanding local scope (the "private" nature of function variables).
# ----6. Writing reusable, dynamic code
# ----7. Default Parameters
# ----8. conditional logic inside functions   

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

# Online Store Checkout
def process_order(item_price, quantity, shipping_fee=10.0):
    
    total_cost = ((item_price * quantity) + shipping_fee)
    print('Your Total_cost is', total_cost)
    return total_cost


process_order(44, 7)
process_order(44, 7, 11)

# Line-by-Line Breakdown:

# 1. def process_order(item_price, quantity, shipping_fee=10.0):
#   - You are building a custom machine named process_order. 
#   - It requires two inputs (item_price and quantity), and has one backup input (shipping_fee=10.0)
#    which is used automatically if you don't provide a third number.

# 2. **total_cost = ((item_price * quantity) + shipping_fee)**
#   - Inside the machine, Python takes the numbers you passed, multiplies price by quantity, adds the shipping fee, and saves that total into a temporary variable called total_cost.

# 3. print('Your Total_cost is', total_cost)
#   - This just prints the text and the number to your terminal screen.

# 4. return total_cost
#   - This sends the final number out of the function so it isn't trapped inside.

# 5. process_order(44, 7)
#   - You turn the machine on. 44 is assigned to item_price, and 7 is assigned to quantity. Because you didn't provide a third number, Python automatically grabs the backup 10.0 for shipping_fee. 
#  - Math: (44 * 7) + 10.0 = 318.0.

# 6. process_order(44, 7, 11)
#   - You turn the machine on a second time. 44 goes to item_price, 7 goes to quantity, and 11 is explicitly passed as the third argument, which overrides the default backup 10.0.
#   - Math: (44 * 7) + 11 = 319.

# In Python, if you have a mix of regular parameters and default parameters, 
# all regular parameters must come first, followed by the default parameters.

# Cinema Ticket Calculator

def calculate_ticket_price(base_price, seat_type='Standard', vip_acess=False):
    final_price = base_price
    
    if seat_type == 'Balcony':
        final_price = final_price + 20
        
    if vip_acess == True:
        final_price = final_price + 15
        
    return final_price

ticket_1 = calculate_ticket_price(50)   
print('Test 1 (Standard, No VIP):', ticket_1)

ticket_2 = calculate_ticket_price(50, 'Balcony')
print('Test 2 (Balcony, No VIP):', ticket_2)

ticket_3 = calculate_ticket_price(50, 'Balcony', True)
print('Test 3 (Balcony + VIP):', ticket_3)


def calculate_bonus(salary, performance='Good'):
    
    if performance == 'Excellent':
        return salary * 1.20
    
    elif performance == 'Good':
        return salary * 1.10
    
    else:
        return salary * 1.05
    
emplopee_1 = calculate_bonus(5000, 'Good')
print("Good performance so 10% bonus :", emplopee_1)

emplopee_2 = calculate_bonus(5000, 'Excellent')
print('Excellent performance so 20% bonus :', emplopee_2)

emplopee_3 = calculate_bonus(5000, 'Average')
print('Average performance so 5% bonus :',emplopee_3)


# ==========================================
# TOPIC: ARBITRARY POSITIONAL ARGUMENTS (*args)
# ==========================================
# 
# 1. WHAT IT DOES:
#    - The asterisk (*) collects any number of extra positional arguments passed 
#      to the function and packs them into a single TUPLE inside the function.
#    - "args" is just a standard naming convention; the * operator is what does 
#      the actual packing (e.g., *numbers, *snacks, *args).
#
# 2. KEY CHARACTERISTICS:
#    - Flexibility: Works with 0, 1, or many arguments. Passing nothing results 
#      in an empty tuple: `()`.
#    - Tuple Operations: Because it is a tuple, you can loop through it 
#      (for item in args), check its size (len(args)), or access items by index (args[0]).
#
# 3. PARAMETER ORDER RULE:
#    - Regular parameters must ALWAYS come before *args.
#      Example: def my_function(required_param, *args):
#    - Any parameters placed after *args become keyword-only parameters.
#
# 4. EXAMPLE TRACE (add_all):
#    def add_all(*numbers):
#        total = 0
#        for num in numbers:       # numbers is a tuple (e.g., (10, 20))
#            total += num
#        return total
#
#    - add_all(10, 20)           -> numbers = (10, 20) -> returns 30
#    - add_all(5, 10, 15, 20)    -> numbers = (5, 10, 15, 20) -> returns 50
#    - add_all()                 -> numbers = () -> returns 0
# ==========================================

def eat_snacks(*snacks):
    print('Yum! i ate:', snacks)
eat_snacks('Apple', 'Cookie', 'Banana')

def calculate_average_score(*scores):
    total = 0
    for score in scores:
        total += score
        
    average = total / len(scores)
    return average
 
print(calculate_average_score(100, 15))
print(calculate_average_score(87, 68, 76, 80, 78))

# =====================================================
# Lesson 3: Using the Packed Tuple (Looping & Indexing)

def analyze_scores(*scores):
    
    if len(scores) == 0:
            print('No scores provided! duh')
            return 
        
    print(len(scores))
    print(max(scores))
    print(min(scores))
    
    for index, score in enumerate(scores):
        print('Score', index + 1, ':', score)
        
analyze_scores(88, 92, 75, 80)
analyze_scores(100, 50)
analyze_scores()

# *args + Required Parameters

def greet_all(greeting, *names):
    for name in names:
        print(greeting, name)

greet_all("Hello", "Ali", "Sara", "Omar")
greet_all("Hi", "John", "Jane")