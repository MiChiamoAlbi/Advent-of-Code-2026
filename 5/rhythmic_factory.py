import urllib
from urllib.request import Request

import sys
sys.path.insert(1, "../")
from AdventOfCode26.cookie_session import cookie

url = "https://adventofcode.com/2026/day/5/input"

req = Request(url, headers={"Cookie": "session="+cookie})
page = urllib.request.urlopen(req).read()

buttons = page.decode("utf8")

def extract_options(buttons):
    buttons_list = []
    button = ''

    for i in buttons:
        if i == '[' or i == ' ':
            continue
        elif i == ']':
            buttons_list.append(button)
            button = ''
        else:
            button += i

    return buttons_list

def fancy_microwave(opts):
    display = 0

    for opt in opts:
        if opt == 'bksp':
            if display > 9:
                display = int(str(display)[:-1])
            else:
                display = 0
        elif opt == 'oct':
            display = int(oct(display)[2:])
        elif opt[0] == '*':
            display = display * int(opt[1:])
        elif opt[0] == '/':
            display = display // int(opt[1:])
        elif '->' in opt:
            opt = opt.split('->')
            display = int(str(display).replace(opt[0], opt[1]))
        else:
            display = int(str(display) + opt)

    return display

buttons_list = extract_options(buttons)

n_options = len(buttons_list)
tot = []
for i in range(n_options):
    for j in range(n_options):
        for k in range(n_options):
            tmp = fancy_microwave([buttons_list[i], buttons_list[j], buttons_list[k]])
            if tmp not in tot:
                tot.append(tmp)

print("Sum of all reachable numbers:")
print(sum(tot))