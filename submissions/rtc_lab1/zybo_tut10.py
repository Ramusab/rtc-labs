# -*- coding: utf-8 -*-
"""
Created on Tue Mar  9 17:45:39 2021
@author: Net
$list 90
$comment Search for the $comment string
"""
import time,os

wdir = os.getcwd()
print('Current Working Directory:',wdir)

def list_scripts():
    file_list = []
    for file in os.listdir("."):
        if file.endswith(".py"):
            file_list.append(file)

    for i,file in enumerate(file_list):
        print('{:4d}\t{}'.format(i,file))
    return file_list

file_list = list_scripts()

#===========================================================================
# TODO:
#   change the code such that only the first occurrence of $comment is found!
#   because this fails for particularly THIS python script
#===========================================================================
# ===== SOLUTION =====
# Why the original fails for THIS file:
#   The loop kept scanning after the first hit, so every later line that
#   contains the text '$comment' (the `if '$comment' in line:` code lines!)
#   overwrote the real description from the docstring header.
# Fix: stop reading the file at the first hit with `break`.
#
# Second bug in the original $list search:
#   position = line.find('$line')   -> '$line' never occurs, find() returns -1,
#   so the slice only worked by luck when '$list' started in column 0.
#   Fixed below: search for '$list' and skip len('$list') characters.
#
# encoding='utf-8' because the tutorial files contain non-ASCII chars (e.g. the
# euro sign in tut15); errors='replace' so a stray byte cannot crash the scan.

COMMENT_TAG = '$comment'
LIST_TAG = '$list'

print('\nPython scripts with comment string:-----------------')
c_list = []
for file in file_list:
    with open(file, 'r', encoding='utf-8', errors='replace') as f:
        for line in f:
            if COMMENT_TAG in line:
                position = line.find(COMMENT_TAG)
                comment = line[position+len(COMMENT_TAG):].strip()
                c_list.append([file,comment])
                break                     # <-- only the FIRST occurrence

for item in c_list:
    print(item[0],item[1])

print('\nPython scripts with list index:-----------------')
l_list = []
for file in file_list:
    with open(file, 'r', encoding='utf-8', errors='replace') as f:
        cfound = False
        lfound = False
        comment = ''
        index = None
        for line in f:
            if not cfound and COMMENT_TAG in line:
                cfound = True
                position = line.find(COMMENT_TAG)
                comment = line[position+len(COMMENT_TAG):].strip()
            if not lfound and LIST_TAG in line:
                position = line.find(LIST_TAG)
                try:
                    # first word after '$list' must be an integer
                    index = int(line[position+len(LIST_TAG):].split()[0])
                    lfound = True
                except (ValueError, IndexError):
                    pass                  # '$list' in normal code, keep looking
            if cfound and lfound:
                break                     # both tags found, stop reading
        if lfound:
            l_list.append([file,index,comment])

l_list = sorted(l_list, key = lambda x: x[1])  # sort by the $list index
for item in l_list:
    print('{}\t{}\t{}'.format(item[0],item[1],item[2]))

# The original version called the Windows-only `copy` command via os.system
# (on the Zybo this just prints "sh: copy: not found").
# Portable version with shutil, switched OFF by default so running this
# script does not create a renumbered copy of every tutorial.
MAKE_RENUMBERED_COPIES = False
if MAKE_RENUMBERED_COPIES:
    import shutil
    os.makedirs('tuts', exist_ok=True)
    for i,item in enumerate(l_list):
        dst = os.path.join('tuts', 'zybo_tut{:d}.py'.format(i))
        print('copy {} -> {}'.format(item[0], dst))
        shutil.copy(item[0], dst)
# ===== END SOLUTION =====

while True:
    time.sleep(1)
