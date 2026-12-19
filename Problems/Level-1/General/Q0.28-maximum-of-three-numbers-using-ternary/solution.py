"""
Problem: Q0.28 - Maximum of Three Numbers using Ternary
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-19
Language: python
"""

a,b,c = map(int, input().split())
if (a>=b and a>=c):
  max_num = a
elif (b>=a and b>=c):
  max_num = b
else:
  max_num = c
print(max_num)
