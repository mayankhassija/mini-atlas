# Python (FizzBuzz 1–30): Print numbers 1 to 30; for multiples of 3 print Fizz, multiples of 5 print Buzz, multiples of both 3 and 5 print FizzBuzz, otherwise print the number.

for i in range(1, 30):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)


# PS C:\Users\Admin\Documents\mini-atlas> python FizzBuzz.py
# 1
# 2
# Fizz
# 4
# Buzz
# Fizz
# 7
# 8
# Fizz
# Buzz
# 11
# Fizz
# 13
# 14
# FizzBuzz
# 16
# 17
# Fizz
# 19
# Buzz
# Fizz
# 22
# 23
# Fizz
# Buzz
# 26
# Fizz
# 28
# 29
# PS C:\Users\Admin\Documents\mini-atlas> 

# SELECT * FROM world.city;
# import matplotlib as mt 

