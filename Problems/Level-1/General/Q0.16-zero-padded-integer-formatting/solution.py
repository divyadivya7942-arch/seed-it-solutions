"""
Problem: Q0.16 - Zero Padded Integer Formatting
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
    if len(data) >= 2:
       a = int(data[0])
       b = int(data[1])
       print(f"{a}{b:017d}")
      
      
    pass

if __name__ == '__main__':
    main()
