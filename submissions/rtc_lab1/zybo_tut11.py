# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021
@author: Net
$list 100
$comment Dictionary introduction
"""
import time

price_dict = {'apples': 100, 'bananas':70,'oranges': 110}
print(type(price_dict),price_dict)

for key in price_dict:
    print('KEY=',key,'VALUE=',price_dict[key])

with open('dict.txt','w') as f:
    f.write(str(price_dict))

with open('dict.txt','r') as f:
    loaded_dict = eval(f.read())
print('loaded dictionary:',loaded_dict)

#==================================================================================================
# TODO: change the dictionary such that the price becomes the key and the fruit becomes the value !
#       save the dictionary to a text file, reload it again and print it out
#==================================================================================================
# ===== SOLUTION =====
import ast

# Swap key and value for every (key, value) pair.
# Works here because all prices are unique. If two fruits had the same price,
# the later one would silently overwrite the earlier one (keys must be unique).
inv_dict = {price: fruit for fruit, price in price_dict.items()}
print('\ninverted dictionary:', inv_dict)

with open('dict_inv.txt','w') as f:
    f.write(str(inv_dict))

# ast.literal_eval only accepts Python literals (dict, list, numbers, strings),
# so unlike eval() it cannot execute arbitrary code that someone put in the file.
with open('dict_inv.txt','r') as f:
    loaded_inv = ast.literal_eval(f.read())
print('reloaded inverted dictionary:', loaded_inv)

for price in sorted(loaded_inv):
    print('KEY=', price, 'VALUE=', loaded_inv[price])

# Comparison: original vs inverted
print('\nlookup by fruit: price_dict["bananas"] =', price_dict['bananas'])
print('lookup by price: inv_dict[70]          =', loaded_inv[70])
print('round trip equal to original:', {v: k for k, v in loaded_inv.items()} == price_dict)
# ===== END SOLUTION =====

while True:
    time.sleep(1)
