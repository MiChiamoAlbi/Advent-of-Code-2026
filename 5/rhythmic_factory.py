import urllib
from urllib.request import Request

import sys
sys.path.insert(1, "../")
from AdventOfCode26.cookie_session import cookie

import itertools

url = "https://adventofcode.com/2026/day/5/input"

req = Request(url, headers={"Cookie": "session="+cookie})
page = urllib.request.urlopen(req).read()

buttons = page.decode("utf8")
# buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"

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

def fancy_microwave(display, opt):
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

permutations = list(itertools.product(list(range(n_options)), repeat=3))

for perm in permutations:
    display = 0
    for index in perm:
        display = fancy_microwave(display, buttons_list[index])
    if display not in tot:
        tot.append(display)

print("Sum of all reachable numbers with three buttons:")
print(sum(tot))

new = True
i = 0
tot = [0]
while new:
    new = False

    for t in tot:
        for button in buttons_list:
            display = fancy_microwave(t, button)

            if display < 10000 and display not in tot:
                tot.append(display)
                new = True
    
print("Sum of all reachable numbers with any number of buttons:")
print(sum(tot))