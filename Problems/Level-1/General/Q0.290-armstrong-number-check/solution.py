"""
Problem: Q0.290 - Armstrong Number Check
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2027-01-01
Language: python
"""

n=int(input())
s=str(n)
p=len(s)
total=0
for i in s:
  total+=int(i)**p
if total==n:
  print("Yes")
else:
  print("No")
