# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021
@author: Net
$list 110
$comment Dictionary conversion into list
"""
import time

price_dict = {'bananas':70,'oranges': 110,'apples': 100}

price_list = list(price_dict)
print(type(price_list),price_list)

price_items = price_dict.items()
print(type(price_items),price_items)

sorted_price_items = sorted(price_items)       # converts to a list
print(type(sorted_price_items),sorted_price_items)
print(type(sorted_price_items[0]),sorted_price_items[0])

for item in sorted_price_items:
    fruit, price = item
    print(fruit,price)

sorted_price_items = sorted(price_items,key=lambda x: x[1])   # converts to a list
print(type(sorted_price_items),sorted_price_items)

for item in sorted_price_items:
    fruit, price = item
    print(fruit,price)

#==========================================================
# TODO: 1) get the number of Python files (.py), VHDL-files (.vhd) and plain text files (.txt)
#          in your working directory
#       2) Create a dictionary where: KEY is the file extension, value is the number of such files
#       3) Create a list from this dictionary and sort it with descending order, print the result
#==========================================================
# ===== SOLUTION =====
import os

extensions = ['.py', '.vhd', '.txt']

# 1) + 2) start every counter at 0 so extensions with no files still appear
ext_count = {ext: 0 for ext in extensions}
for file in os.listdir('.'):
    if not os.path.isfile(file):
        continue
    ext = os.path.splitext(file)[1].lower()    # 'zybo_tut0.py' -> '.py'
    if ext in ext_count:
        ext_count[ext] += 1

print('\nfile count per extension (dict):', ext_count)

# 3) .items() -> list of (ext, count) tuples, sorted by count (index 1), descending
ext_list = sorted(ext_count.items(), key=lambda x: x[1], reverse=True)
print('sorted list (descending):', ext_list)
for ext, count in ext_list:
    print('{:>5}  {:3d} files'.format(ext, count))
# ===== END SOLUTION =====

while True:
    time.sleep(1)
