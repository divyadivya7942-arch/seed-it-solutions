"""
Problem: Q0.209 - Check Happy Number
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2027-01-01
Language: python
"""

n=int(input())
x=int(n**0.5)
if x*(x+1)==n:
  print("YES")
else:
  print("NO")
