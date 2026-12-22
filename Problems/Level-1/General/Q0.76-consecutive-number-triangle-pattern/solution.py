"""
Problem: Q0.76 - Consecutive Number Triangle Pattern
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-22
Language: python
"""

n=int(input())
for row in range(1,n+1):
  for column in range(1,row+1):
    print(column,end="")
  print()
