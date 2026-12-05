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

# solo Task 5
# GOAL: add up every number in a list, using a loop instead of sum().
# MECHANICS:
#   - 'total = 0' sits BEFORE the loop. This is the accumulator; it is
#     created once so it survives across every pass of the loop.
#   - 'total += num' is short for 'total = total + num'. Each pass folds
#     the current item into the running total.
#   - 'return total' is OUTSIDE the loop, aligned with 'for'. If it were
#     indented inside, the function would quit after the first number
#     and you would get 10 instead of 60.
# WHY IT WORKS: the loop walks the list once, left to right, and the
# accumulator keeps the memory of what came before it.
def sum_list(nums):
    total = 0
    
    for num in nums:
        total += num
    return total

total_nums = [10, 20, 30]
print(sum_list(total_nums))

# Solo Task 6
# GOAL: count how many words are longer than 4 characters.
# MECHANICS:
#   - Same accumulator pattern as Task 5, but the accumulator counts
#     instead of adds: 'count += 1' only happens for matching items.
#   - 'len(word) > 4' is a comparison, so it produces a BOOLEAN:
#     True or False. Python treats True as 1 and False as 0, which is
#     why 'count += len(word) > 4' can add the comparison directly.
#   - This is a real Python trick, not a bug — but it is implicit. The
#     explicit version is easier to read and is what a team would want:
#         if len(word) > 4:
#             count += 1
# WHY IT WORKS: every word contributes either 1 (long) or 0 (short),
# so the total is exactly the number of long words.
# CHECK: "data" -> 4, so NOT counted. "loop" -> 4, NOT counted.
#        "python" -> 6, "analyst" -> 7 -> answer is 2. Correct.
def count_long_words(words):
    count = 0
    
    for word in words:
        count += len(word) > 4  
    return count

word_list = ["data", "python", "sql", "analyst", "loop"]
print(count_long_words(word_list))

# Solo Task 7
# GOAL: build a NEW list containing only the even numbers.
# MECHANICS:
#   - 'even_numbers = []' is created BEFORE the loop. Unlike a number
#     accumulator, a list is meant to GROW, so it is never reset.
#   - 'num % 2 == 0' uses modulo: it gives the remainder of the division.
#     An even number has remainder 0. This is the standard even/odd test.
#   - 'append()' adds to the END of the list. The order of the input is
#     preserved because you walk the list in order.
#   - You return the LIST, not a count, because the caller wants the
#     values themselves.
# WHY IT WORKS: the loop acts as a filter — it decides per item whether
# the item earns a place in the result.
def get_even_numbers(nums):
    even_numbers = []
    
    for num in nums:
        if num % 2 == 0:
            even_numbers.append(num)
    return even_numbers

numbers = [3, 8, 11, 14, 7, 20]
print(get_even_numbers(numbers))

# solo Task 8
# GOAL: same filter pattern as Task 7, but the cutoff is a PARAMETER
# instead of a hard-coded number.
# MECHANICS:
#   - 'min_sale' is passed in at call time, so ONE function serves any
#     threshold: 100 today, 250 tomorrow. No editing the function body.
#   - 'sale >= min_sale' keeps values AT or ABOVE the cutoff. The '='
#     matters: with min_sale=100, a sale of exactly 100 is kept.
#   - Everything else mirrors Task 7: empty list before the loop,
#     append inside the if, return the list outside the loop.
# WHY IT WORKS: parameters turn a one-off script into a reusable tool.
# This is the first solo task where the function is genuinely generic.
def filter_high_sales(sales, min_sale):
    high_sale = []
    
    for sale in sales:
        if sale >= min_sale:
            high_sale.append(sale)
            
    return high_sale
print(filter_high_sales([120, 45, 300, 80, 500], 100))

# solo task 9
# GOAL: walk a DICTIONARY (not a list) and return the NAMES of the items
# whose price meets the limit.
# MECHANICS:
#   - 'items.items()' unpacks each entry into TWO variables:
#     'name' (the key) and 'price' (the value). One loop pass = one pair.
#   - The test runs on the VALUE (price), but the append stores the KEY
#     (name). Mixing those up is the classic bug here — the caller wants
#     "Laptop", not 1200.
#   - An empty list before the loop, append inside the if, return outside.
# WHY IT WORKS: iterating '.items()' gives you access to both halves of
# every pair, so you can filter on one half and collect the other.
# BOUNDARY CHECK: limit=300 and Monitor is exactly 300 -> included.
# If the brief had said "over 300", this would need '>' not '>='.
def get_expensive_items(items, limit):
    expensive_item = []
    for name, price in items.items():
        if price >= limit:
            expensive_item.append(name)
    return expensive_item
products = {"Laptop": 1200, "Mouse": 25, "Monitor": 300, "Keyboard": 45}
print(get_expensive_items(products, 300))

# solo task 10
# GOAL: COUNT how many entries meet a threshold — a count, not a list,
# and on a dictionary instead of a list.
# MECHANICS:
#   - This is Task 6's counting pattern crossed with Task 9's dictionary
#     loop: the loop shape comes from Task 9, the accumulator comes from
#     Tasks 5 and 6.
#   - 'count = 0' before the loop; 'count += 1' only inside the if;
#     'return count' outside the loop.
#   - Nothing is stored except the running number, because the caller
#     only asked "how many", not "which ones".
# WHY IT WORKS: you need one bit of memory (the count) and one decision
# per pair. That is all a count-with-condition ever requires.
# CHECK: Apples 12 >= 5 yes, Bananas 3 no, Oranges 8 yes, Mangoes 0 no
#        -> 2. Correct.
def count_in_stock(inventory, min_qty):
    count = 0
    for item, quantity in inventory.items():
        if quantity >= min_qty:
            count += 1
    return count
in_stock = {"Apples": 12, "Bananas": 3, "Oranges": 8, "Mangoes": 0}
print(count_in_stock(in_stock, 5))

# =====================================================================
# CONCEPT 8: *ARGS (ACCEPTING ANY NUMBER OF ARGUMENTS) ## — skim tier
# =====================================================================

#*args removes that limit. It collects every extra positional argument into a tuple:

def total(*prices):
    print(prices)          # tuple of whatever you passed
    return sum(prices)

print(total(10, 20, 30))       # (10, 20, 30) -> 60
print(total(5))                # (5,) -> 5
print(total())                 # () -> 0


# =====================================================================
# CONCEPT 9: **KWARGS — SAME SKIM TREATMENT
# =====================================================================

# **kwargs does for keyword arguments what *args does for positional ones. 
# It collects every key=value you pass into a dictionary:

def show_info(**details):
    print(details)              # dict
    for key, value in details.items():
        print(key, "->", value)

show_info(name="Ali", city="Dubai", role="Analyst")
{'name': 'Ali', 'city': 'Dubai', 'role': 'Analyst'}
# name -> Ali
# city -> Dubai
# role -> Analyst

def build_record(**fields):
    print(fields["name"])
    print(len(fields))

build_record(name="Rezi", age=22, city="Dubai")


# ============================================================
# CONCEPT 10: FUNCTIONS CALLING OTHER FUNCTIONS
# ============================================================
# - One function can call another function inside its body, letting
#   you break a big job into small, single-purpose helper functions.
# - The helper must return a value (not just print) so the caller can
#   use that result in its own calculation or decision.
# - Execution flows in and out: the outer function pauses at the call,
#   the helper runs and returns, and the outer function resumes.
# - Define both functions before calling the outer one; Python only
#   looks up the helper name when the outer function actually runs.

# --- Task 1: Chained checkout pipeline ---
def apply_discount(price):
    return price * 0.90

def add_shipping(price):
    return price + 15

def checkout(price):
    total = apply_discount(price)
    final_total = add_shipping(total)
    return final_total

print(checkout(200))

# --- Task 2: Cart subtotal + tax ---
def sum_cart(prices):
    total = 0
    for price in prices:
        total = total + price
    return total

def add_tax(amount, rate=0.05):
    return amount + (amount * rate)

def calculate_bill(prices):
    subtotal = sum_cart(prices)
    total = add_tax(subtotal)
    return total

print(calculate_bill([50, 100, 50]))

# --- Task 3: Filter and count pipeline ---
def filter_above(nums, limit):
    result = []
    for num in nums:
        if num >= limit:
            result.append(num)
    return result

def count_items(items):
    count = 0
    for item in items:
        count += 1
    return count

def count_above(nums, limit):
    filtered = filter_above(nums, limit)
    result = count_items(filtered)
    return result

print(count_above([10, 60, 25, 80, 100], 50))

# --- Task 4: Clean price strings and sum revenue ---
def clean_price(text):
    price = text.replace('$', "")
    return float(price)

def total_revenue(price_strings):
    total = 0
    for price in price_strings:
        cleaned = clean_price(price)
        total += cleaned
    return total
print(total_revenue(["$50", "$120", "$30"]))

# --- Task 5: Grade and count passes ---
def get_grade(score):
    if score >= 50:
        return 'Pass'
    else:
        return 'Fail'
    
def count_passes(scores):
    count = 0
    for score in scores:
        grade = get_grade(score)
        if grade == 'Pass':
            count += 1
    return count

print(count_passes([40, 55, 80, 49, 90]))    

# --- Solo Task 6: Count VIP customers ---
def is_vip(spend):
    if spend >= 500:
        return True
    else:
        return False
    
def count_vips(spends):
    count = 0
    for spend in spends:
        vip = is_vip(spend)
        if vip :
            count += 1
    return count

print(count_vips([200, 650, 100, 900, 500]))

# --- Solo Task 7: Bonus payroll total ---
def apply_bonus(salary):
    if salary < 3000:
        return salary + 500
    else:
        return salary

def total_payroll(salaries):
    total = 0
    for salary in salaries:
        updated = apply_bonus(salary)
        total += updated
    return total

print(total_payroll([2000, 4000, 2500]))  

# ============================================================
# CONCEPT 11: LAMBDA FUNCTIONS
# ============================================================
# - A lambda is a small, anonymous (nameless) one-line function:
#   lambda parameters: expression
# - No 'def' or 'return' keyword: Python automatically evaluates and
#   returns the single expression after the colon.
# - Best for short, throwaway operations (like passing a 'key=' rule
#   to sorted()) instead of writing a full def function.

# Quick example: 5% tax calculator
add_tax = lambda price: price * 1.05
print(add_tax(5))

# --- Task 1: Basic lambda (1 parameter) ---
discount = lambda price: price * 0.90
print(discount(200))

# --- Task 2: Multiple parameters ---
order_total = lambda price, qty: price * qty
print(order_total(25, 4))

# --- Task 3: Sorting with lambda (key= tells sorted() which value to compare) ---
Given_sales = [("Ali", 400), ("Sara", 1200), ("Omar", 750)]
sorted_sales = sorted(Given_sales, key=lambda item: item[1])
print(sorted_sales)

# --- Solo Task 4: Sorting 3-item tuples by salary (index 2) ---
employees = [("Ali", "Data", 4000), ("Sara", "HR", 3200), ("Omar", "Data", 5500)]
sorted_employees = sorted(employees, key=lambda item: item[2])
print(sorted_employees)