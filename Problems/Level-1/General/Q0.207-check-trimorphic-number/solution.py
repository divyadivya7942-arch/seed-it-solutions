"""
Problem: Q0.207 - Check Trimorphic Number
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2027-01-01
Language: python
"""

n=int(input())
for i in range(1,n+1):
  s=str(i)
  total=0
  for j in range(len(s)):
    total+=int(s[j])**(j+1)
  if total==i:
    print(i,end=" ")
