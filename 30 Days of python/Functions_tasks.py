# ============================================================
# CONCEPT 1: DEFINING VS. CALLING A FUNCTION
# ============================================================
# - def creates the function; calling it with () runs it.

# --- Task 1: Basic Welcome ---
def welcome_analyst():
    print('Welcome back to the dashboard!')

welcome_analyst()


# --- Task 2: Reusable Divider ---
def print_divider():
    print("_________________________")

print_divider()
print_divider()


# --- Task 3: Multi-line Checklist ---
def daily_checklist():
    print('''\t1. Check database
\t2. Clean missing rows
\t3. Export report''')

daily_checklist()


# --- Task 4: Multiple Functions in Sequence ---
def start_report():
    print('Starting report......')

def end_report():
    print('Report finished!')

start_report()
end_report()


# ============================================================
# CONCEPT 2: PARAMETERS (GIVING INPUTS TO A FUNCTION)
# ============================================================
# - Parameters act as placeholders for values passed in at call time.

# --- Task 1: 1 Parameter ---
def greet_analyst(name):
    print('Welcome', name)

greet_analyst('Kyro')
greet_analyst('Rezi')


# --- Task 2: 1 Parameter + Math ---
def double_price(price):
    print(price * 2)

double_price(50)
double_price(12.5)


# --- Task 3: 2 Parameters ---
def add_numbers(x, y):
    print(x + y)

add_numbers(10, 25)
add_numbers(100, 200)


# --- Task 4: 2 Parameters (Analyst Style) ---
def show_order(item, quantity):
    print(f'Order: {quantity} x {item}')

show_order('Coffee', 3)
show_order('Tea', 3)


# ============================================================
# CONCEPT 3: RETURN VS. PRINT()
# ============================================================
# - print() displays to the screen and gives back None.
# - return sends a value back so you can store or reuse it.

# --- Task 1: print() returns None ---
def show(a, b):
    print(a * b)

result = show(5, 4)
print(result)


# --- Task 2: return sends back the value ---
def multiply(a, b):
    return a * b

answer = multiply(5, 4)
print(answer)


# --- Task 3: Reusing a returned value ---
def square(n):
    return n * n

squared = square(6)
print(squared + 4)


# --- Task 4: Order total calculation ---
def order_total(price, quantity):
    return price * quantity

bill = order_total(12.5, 4)
print('Total bill:', bill)


# ============================================================
# CONCEPT 4: DEFAULT PARAMETERS
# ============================================================
# - Default values are used when no argument is passed for that parameter.
# - Regular (required) parameters must always come before default ones.

# --- Task 1: Default shipping speed ---
def ship_order(item, speed='standard'):
    print(item, speed)

ship_order('Laptop')
ship_order('Laptop', 'Express')


# --- Task 2: Default tax rate ---
def final_price(amount, tax_rate=0.05):
    return amount + (amount * tax_rate)

print(final_price(200))
print(final_price(200, 0.10))


# --- Task 3: Multiple defaults ---
def describe_employee(name, department='Data', level='Junior'):
    print(f'Name: {name}\nDepartment: {department}\nLevel: {level}')

describe_employee('Ali')
describe_employee('Sara', 'Engineering')
describe_employee('Omar', 'Data', 'Senior')


# --- Task 4: Keyword argument override ---
describe_employee('Mona', level='Lead')


# ============================================================
# CONCEPT 5: LOCAL VS. GLOBAL VARIABLES (SCOPE)
# ============================================================
# - Variables created inside a function are local (private to that function).
# - Variables created outside can be read inside, unless shadowed locally.

# --- Task 1: Reading a global variable ---
store_name = 'FreshMart'

def print_receipt():
    print('Thank you for shopping at', store_name)

print_receipt()


# --- Task 2: Local variable returned out ---
def make_discount(price):
    discount = price * 0.10
    return discount

final = make_discount(100)
print(final)


# --- Task 3: Local shadowing global ---
score = 50

def test_score():
    score = 99
    print('Inside:', score)

test_score()
print('Outside:', score)


# --- Task 4: Global rate used in local calculation ---
tax_rate = 0.05

def net_total(amount):
    total = amount + (amount * tax_rate)
    return total

invoice = net_total(400)
print(invoice)


# ============================================================
# CONCEPT 6: IF / ELIF / ELSE INSIDE FUNCTIONS
# ============================================================

# - A conditional inside a function lets ONE function return different
#   results depending on the argument it receives.
# - Branches are checked top to bottom; the FIRST True branch wins and
#   the rest are skipped, so order the conditions from most to least strict.
# - return exits the function immediately, so nothing after it in that
#   branch runs, and a trailing else is not strictly required.
# - elif is only reached if every condition above it was False.

# --- Task 1: Stock status check ---
def check_stock(quantity):
    
    if quantity > 0:
        return 'In stock'
    else:
        return 'Out of stock'
    
print(check_stock(5))
print(check_stock(0))

# --- Task 2: Customer tier classification ---
def customer_tier(spend):
    
    if spend >= 1000:
        return 'Gold'
    elif spend >= 500:
        return 'Silver'
    else:
        return 'Bronze'
    
print(customer_tier(1200))
print(customer_tier(600))
print(customer_tier(150))

# --- Task 3: Conditional discount ---
def apply_discount(amount):
    if amount >= 200:
        return amount * 0.90
    else:
        return amount
    
print(apply_discount(300))
print(apply_discount(100))
print(apply_discount(201))

# --- Task 4: Shipping cost with express flag ---
def shipping_cost(weight, express=False):
    cost = weight * 5
    if express:
        cost += 10
    return cost
    
print(shipping_cost(4))
print(shipping_cost(4, True))
        
# ============================================================
# CONCEPT 7: LOOPS INSIDE FUNCTIONS
# ============================================================
# - A loop inside a function lets ONE function process a whole collection
#   (list, tuple, set) instead of a single value.
# - Create the accumulator BEFORE the loop (total = 0, count = 0, or an
#   empty list). Creating it inside the loop resets it on every pass.
# - Put return OUTSIDE the loop, aligned with 'for'. If it is indented
#   inside the loop, the function exits after the first item only.
# - You can nest if/elif inside the loop body too, to filter items as
#   you walk through them.
# - To build up a collection, append to a list and return the list
#   instead of returning a single number.

# --- Task 1: Sum a list of numbers ---
def sum_orders(orders):
    
    total = 0   
    for order in orders:
        total += order
    return total

total_orders = [45, 120, 15, 200, 80]
print(sum_orders(total_orders))

# --- Task 2: Count items matching a condition ---
def count_high_orders(orders):
    
    count = 0
    for order in orders:
        if order >= 100:
            count += 1
    return count

print(count_high_orders([45, 120, 15, 200, 80]))

# --- Task 3: Build and return a filtered list ---
def get_passing_scores(scores):
    passed = []
    for score in scores:
        if score >= 50:
            passed.append(score)
    return passed

print(get_passing_scores([30, 85, 49, 50, 92]))

# --- Task 4: Loop over dictionary values ---
sales = {"Laptop": 1200, "Mouse": 25, "Monitor": 300}

def total_revenue(sales_dict):
    total = 0
    for price in sales_dict.values():
        total += price
    return total
print(total_revenue(sales))

