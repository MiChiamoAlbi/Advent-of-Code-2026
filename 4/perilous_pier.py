import urllib
from urllib.request import Request

import sys
sys.path.insert(1, "../")
from AdventOfCode26.cookie_session import cookie

url = "https://adventofcode.com/2026/day/4/input"

req = Request(url, headers={"Cookie": "session="+cookie})
page = urllib.request.urlopen(req).read()

barcodes_list = page.decode("utf8").split("\n")

def min_instruction(barcode):
    for mask_dim in range(1, len(barcode)+1):
        mask = [None]*mask_dim

        for chunck in range(len(barcode)//mask_dim+1):
            for mask_index in range(len(mask)):
                index = chunck*len(mask)+mask_index
                if index < len(barcode):
                    if barcode[index] != '?' and not mask[mask_index]:
                        mask[mask_index] = barcode[index]
                    elif barcode[index] != "?" and mask[mask_index] != barcode[index]:
                        break

                    if index >= len(barcode)-1:
                        return len(mask)

            else:
                continue
            break

tot = 0
for barcode in barcodes_list:
    if barcode:
        tot += min_instruction(barcode)

print("Barcode list - separate instructions:")
print(tot)

barcode = ''.join(barcodes_list)
tot = min_instruction(barcode)

print("Merged barcode list - merged instructions:")
print(tot)