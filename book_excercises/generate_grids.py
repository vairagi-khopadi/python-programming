#!/usr/bin/env python3
import random

def get_int(msg, minimum, default):

    while True:

        try:
            line = input(msg)
            if not line and default is not None:
                return default

            i = int(line)
            if i > minimum:
                return i
            print("Must be >=", minimum)

        except ValueError as err:
            print(err)

rows = get_int("rows: ",1, None)
cols = get_int("columns: ", 1, None)
minimum = get_int("Minimum (or Enter for 0): ", -1000000, 0)

default = 1000
if default < minimum:
    default = 2 * minimum
maximum = get_int("Maximum (or Enter for "+ str(default) +": ", minimum, default)

row = 0
while row < rows: 
    line = ""
    col = 0
    while col < cols:
        num = random.randint(minimum, maximum)
        s = str(num)
        line += s.rjust(10)
        col += 1
    print(line)
    row += 1

