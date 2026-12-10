# -*- coding: utf-8 -*-
"""
Created on Tue Mar  9 17:45:39 2021
@author: Net
$list 80
$comment Nested lists demo
"""
import time,os

wdir = os.getcwd()
print('Current Working Directory:',wdir)

def list_scripts():
    file_list = []
    for file in os.listdir("."):
        size = os.path.getsize(file)
        file_list.append([file,size])

    for i,file in enumerate(file_list):
        print('{:4d}\t{}\t{} bytes'.format(i,file[0],file[1]))
    return file_list

result = list_scripts()
sorted_result = sorted(list_scripts(),reverse = True)

print('\n---------------------------------------')
print(result)
print('\n---------------------------------------')
print(sorted_result)
print('\n---------------------------------------')

#====================================================================================
# TODO: 1) from the result list, create a list which only contains the file sizes,
#       2) sort this list in ascending order and print it
#       3) compute and print the sum of all file sizes
#====================================================================================
# ===== SOLUTION =====
# 1) each item is [name, size] -> take index 1
sizes = [item[1] for item in result]

# 2)
sizes_sorted = sorted(sizes)
print('file sizes (ascending):', sizes_sorted)

# 3)
total = sum(sizes)
print('sum of all file sizes:  {} bytes ({:.1f} KiB)'.format(total, total/1024))

# Bonus: sort the [name, size] pairs by SIZE instead of by name.
# sorted() on nested lists compares element 0 first (the name),
# a key function tells it to compare element 1 instead.
by_size = sorted(result, key=lambda item: item[1], reverse=True)
print('largest file:', by_size[0][0], '({} bytes)'.format(by_size[0][1]))
# ===== END SOLUTION =====

while True:
    time.sleep(1)
