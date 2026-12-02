# item_price (integer or float), quantity (integer), item_name (string), and is_paid (boolean).

item_price = 100.50

quantity = 3

item_name = 'name'

is_paid = True

total_cost = item_price * quantity

print(total_cost)
print(type(total_cost))
print(total_cost >= 1000)
print(10 / 2, 10 // 2)
print(is_paid)

# PS C:\Users\Admin\Documents\mini-atlas\week02-basics> uv run variables.py
# 301.5
# <class 'float'>
# False
# 5.0 5
# True