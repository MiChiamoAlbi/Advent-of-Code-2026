import urllib
from urllib.request import Request
import math

import sys
sys.path.insert(1, "../")
from AdventOfCode26.cookie_session import cookie

url = "https://adventofcode.com/2026/day/2/input"

req = Request(url, headers={"Cookie": "session="+cookie})
page = urllib.request.urlopen(req).read()

def distance(pattern, start, end):
    i_s = pattern.index(start)
    i_e = pattern.index(end)

    if i_s < i_e:
        return i_e - i_s
    elif i_s > i_e:
        return len(pattern) - (i_s - i_e)
    else:
        return len(pattern)

waypoints = page.decode("utf8")

pattern = "roygbv"
position = "r"
tot = 0

for i in range(len(waypoints)-1):
    tot += distance(pattern,position,waypoints[i])
    position = waypoints[i]

print("Distance normal path")
print(tot)

dict_path = {}
for i in waypoints:
    if i in dict_path.keys():
        dict_path[i] += 1
    else:
        dict_path[i] = (1)

pattern_new = "r" + pattern[1:][::-1]

waypoints_new = ''
position = "r"
for i in pattern_new:
    if i in dict_path.keys():
        waypoints_new += i * dict_path[i]

position = "r"
tot = 0

for i in range(len(waypoints_new)):
    tot += distance(pattern,position,waypoints_new[i])
    position = waypoints_new[i]
        
print("Distance rearranged path")
print(tot)