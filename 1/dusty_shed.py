import urllib
from urllib.request import Request
import math

import sys
sys.path.insert(1, "../")
from AdventOfCode26.cookie_session import cookie

url = "https://adventofcode.com/2026/day/1/input"

req = Request(url, headers={"Cookie": "session="+cookie})
page = urllib.request.urlopen(req).read()

ids = page.decode("utf8")
ids = list(map(int, ids.split()))

ids_list = []
occurences_list = []
for id in ids:
    if id not in ids_list:
        ids_list.append(id)
        occurences_list.append(1)
    else:
        i = ids_list.index(id)
        occurences_list[i] += 1

occurences_list, ids_list = zip(*sorted(zip(occurences_list, ids_list)))

most_result = math.prod(ids_list[-3:])
print("IDs which appear most often:")
print(ids_list[-3:])
print(most_result)


lest_result = math.prod(ids_list[0:3])
print("IDs which appear less often:")
print(ids_list[0:3])
print(lest_result)