#!/usr/bin/env python3
import sys

zero = [" *** ", "*   *", "*   *", "*   *", "*   *", "*   *", " *** "]
one = ["  *  ", " **  ", "  *  ", "  *  ", "  *  ", "  *  ", " *** "]
two = [" *** ", "*   *", "    *", "   * ", "  *  ", " *   ", "*****"]
three = [" *** ", "*   *", "    *", "  ** ", "    *", "*   *", " *** "]
four = ["   * ", "  ** ", " * * ", "*  * ", "*****", "   * ", "   * "]
five = ["*****", "*    ", "*    ", "**** ", "    *", "*   *", " *** "]
six = [" *** ", "*   *", "*    ", "**** ", "*   *", "*   *", " *** "]
seven = ["*****", "    *", "   * ", "  *  ", " *   ", " *   ", " *   "]
eight = [" *** ", "*   *", "*   *", " *** ", "*   *", "*   *", " *** "]
nine = [" *** ", "*   *", "*   *", " ****", "    *", "*   *", " *** "]

Digits = [zero, one, two, three, four, five, six, seven, eight, nine]

try:
    number = sys.argv[1]
    row = 0
    while row < 7:
        col = 0
        line = ""
        while col < len(number):
            num = int(number[col])
            s = Digits[num][row]
            line += s.replace("*",number[col]) + " "
            col += 1
        print(line)
        row += 1
except IndexError as e:
    print("Usage ./bigdigits.py <number>")
except ValueError as e:
    print(e,"in",number)
