"""
Problem: Q0.17 - Octal or Hexadecimal to Decimal
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    data = sys.stdin.read().split()
    if data:
       s = data[0].strip()
       sign = -1 if s.startswith("-") else 1
       num = s.lstrip("+-")

       if num.lower().startswith("0x"):
          val = int(num, 16)
       elif num.lower().startswith("0o"):
          val = int(num, 8)
       elif num.startswith("0") and len(num) > 1:
          val = int(num, 8)
       else:
          val = int(num, 10)
     
      
       print(sign * val)
    pass

if __name__ == '__main__':
    main()
