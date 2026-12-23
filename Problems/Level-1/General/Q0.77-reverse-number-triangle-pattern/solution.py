"""
Problem: Q0.77 - Reverse Number Triangle Pattern
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-23
Language: python
"""

n=int(input())
for row in range(1,n+1):
  for column in range(row,0,-1):
    print(column,end="")
  print()
