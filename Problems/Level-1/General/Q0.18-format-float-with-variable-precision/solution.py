"""
Problem: Q0.18 - Format Float with Variable Precision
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
       val = float(data[0]) 
       k = int(data[1])
       print(f"{val:.{k}f}")
      
      
    pass

if __name__ == '__main__':
    main()
