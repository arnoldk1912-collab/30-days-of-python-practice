# Concept 1: Defining vs. Calling a Function
# Task 1
def welcome_analyst():
    print('Welcome back to the dashboard!')
welcome_analyst()

# Task 2
def print_divider():
    print("_________________________")
print_divider()
print_divider()
 
# Task 3
def daily_checklist():
    print('''\t  1. Check database\t
          2. Clean missing rows\t
          3.Export report''')
    
daily_checklist()

# Task 4
def start_report():
    print('Starting report......')
def end_report():
    print('Report finished!')
start_report()
end_report()
   
# Concept 2: Parameters (Giving Inputs to a Function)

# Task 1 (1 parameter):
def greet_analyst(name):
    print('Welcome', name)
greet_analyst('Kyro')
greet_analyst('Rezi')

# 2. Task 2 (1 parameter + math):
def double_price(price):
    print(price * 2)
double_price(50)
double_price(12.5)

# Task 3 (2 parameters):
def add_numbers(x,y):
    print (x + y)
add_numbers(10, 25)
add_numbers(100, 200)

# Task 4 (2 parameters, analyst style):
def show_order(item, quantity):
    print(f'Order: {quantity} x {item}')
show_order('Coffie', 3)
show_order('Tea', 3)
 
# Concept 3: return vs print() 

# Task 1
def show(a, b):
    print(a * b)
    
result = show(5, 4)
print(result)

# Task 2
def multiply(a, b):
    return a * b

answer = multiply(5, 4)
print(answer)

# Task 3
def square(n):
    return n * n

squared = square(6)
print(squared + 4)

# Task 4
def order_total(price, quantity):
    return price * quantity

bill = order_total(12.5, 4)
print('Total bill:', bill)

# Concept 4: Default Parameters

# Task 1
def ship_order(item, speed='standard'):
    print(item, speed)
    
ship_order('Laptop')
ship_order('Laptop', 'Express')

# Task 2
def final_price(amount, tax_rate=0.05):
    return amount + (amount * tax_rate)

print(final_price(200))
print(final_price(200, 0.10))

# Task 3
def describe_employee(name, department='Data', level='Junior'):
    print(f'Name: {name}\n Department: {department}\n Level: {level}')
    
describe_employee('Ali')
describe_employee('Sara', 'Engineering')
describe_employee('Omar', 'Data', 'Senior')
# Task 4
describe_employee('Mona', level='lead')

# Concept 5: Local vs. Global Variables (Scope)

# Task 1
store_name = 'FreshMart'

def print_receipt():
    print('Thank you for shooping At', store_name)

print_receipt()
    