import urllib
from urllib.request import Request
import math

import sys
sys.path.insert(1, "../")
from AdventOfCode26.cookie_session import cookie

url = "https://adventofcode.com/2026/day/3/input"

req = Request(url, headers={"Cookie": "session="+cookie})
page = urllib.request.urlopen(req).read()

forest = page.decode("utf8")

size_forest = len(forest)
row = forest.find('\n')
column = size_forest//row

flag = True

def search_square(i):
    actual_col = i%column
    actual_row = actual_col//row
    tot = 0
    for col in range(1, column-actual_col):
        square = 0

        index = i + col
        if index < size_forest:
            if forest[index] == "#":
                square += 1
        else:
            continue

        index = i + col*column
        if index < size_forest:
            if forest[index] == "#":
                square += 1
        else:
            continue

        index = i + col*column + col
        if index < size_forest:
            if forest[index] == "#":
                square += 1
        else:
            continue

        if square == 3:
              tot += 1
    return tot

tot = 0
for i in range((int(row)-1)*int(column) -1):
    if forest[i] == "#":
        tot += search_square(i)

print("No rotations:")
print(tot)


# I want to use Numpy!!!

# 1) x, y
# 2) x+a, y-b
# 3) x+b, y+a
# 4) x+a+b, y-b+a

def search_square_rotated(i):
    actual_col = i%column
    
    tot = 0
    for col in range(1, column-actual_col):
        
        for b in range(col):
            square = 0
            a = col - b

            index = i - b*column + a
            if index < size_forest and index >= 0:
                if forest[index] == "#":
                    square += 1
                else:
                    continue
        
            index = i + a*column + b
            if index < size_forest and index >= 0:
                if forest[index] == "#":
                    square += 1
            else:
                continue
    
            index = i + (a-b)*column + a + b
            if index < size_forest and index >= 0:
                if forest[index] == "#":
                    square += 1
            else:
                continue
    
            if square == 3:
                    tot += 1
    return tot

tot = 0
for i in range((int(row)-1)*int(column) -1):
    if forest[i] == "#":
        tot += search_square_rotated(i)

print("Rotations:")
print(tot)