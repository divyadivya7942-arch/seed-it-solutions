"""
Problem: Q0.22 - Print Float in Scientific Notation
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
       float_val = float(data[0])
       print(f"{float_val:.6e}")
      
    pass

if __name__ == '__main__':
    main()
