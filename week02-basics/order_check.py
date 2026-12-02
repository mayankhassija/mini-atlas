# Defines price (int or float), qty (int), and discount_pct (float, e.g., 0.1 for 10%).
price = 10.5
qty = 4
discount_pct = 0.1

# Calculates gross_total = price * qty and net_total = gross_total * (1 - discount_pct).
gross_total = price * qty
net_total = gross_total * (1 - discount_pct)

# Prints net_total, type(net_total), and whether net_total > 200 (using >).
print(net_total)
print(type(net_total))
print(net_total > 200)

# PS C:\Users\Admin\Documents\mini-atlas\week02-basics> uv run order_check.py
# 37.800000000000004
# <class 'float'>
# False
# PS C:\Users\Admin\Documents\mini-atlas\week02-basics> 