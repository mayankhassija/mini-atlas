# Suppose is_active = True and has_coupon = False. What do is_active and has_coupon, is_active or has_coupon, and not has_coupon evaluate to?
is_active = True
has_coupon = False
age = 29

print(is_active and has_coupon)
print(is_active or has_coupon)
print(not has_coupon)

# Combine comparison/boolean checks for an order eligibility rule.

if (is_active or has_coupon and age < 30):
    print("Eligible")

if (is_active and has_coupon or age < 30):
    print("Eligible 2")

if (has_coupon or is_active or age < 30):
    print("Eligible 3")

# False
# True
# True
# Eligible
# Eligible 2
# Eligible 3

# Convert a numeric string (like "250") into an int or float before doing arithmetic.
# print('250' + 50)
# TypeError: can only concatenate str (not "int") to str
print(int("250") + 50)
# 300

# Check what happens if you try int("abc") or int("10.5") (spoiler: one or both can raise a ValueError).
# print(int("abc"), int("10.5"))
# Traceback (most recent call last):
#   File "c:\Users\Admin\Documents\mini-atlas\week02-basics\logic_and_cast.py", line 34, in <module>
#     print(int("abc"), int("10.5"))
#           ~~~^^^^^^^
# ValueError: invalid literal for int() with base 10: 'abc'

# Prediction question: What do you think int("10.5") does in Python—does it return 10, 11, or raise an error?
print(int(10.5)) # converts 10.5 to 10
 
# Define raw_qty = "4" and raw_price = "120.5"
raw_qty = "4"
raw_price = "120.5"

# Convert them with int() and float(), compute order_total, and print order_total and type(order_total)
qty = int(raw_qty)
price = float(raw_price)

order_total = qty * price
print(order_total, type(order_total)) #482.0 <class 'float'>

is_cancelled = 1

# Test a combined rule like is_eligible = (order_total >= 400) and not is_cancelled and print is_eligible
is_eligible = (order_total >= 400) and not is_cancelled
print(is_eligible) # False