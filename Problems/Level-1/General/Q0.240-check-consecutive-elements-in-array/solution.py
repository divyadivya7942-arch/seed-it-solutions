"""
Problem: Q0.240 - Check Consecutive Elements in Array
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2027-01-01
Language: python
"""

n=int(input())
a=list(map(int,input().split()))
if len(set(a))==n and max(a)-min(a)==n-1:
  print("Yes")
else:
  print("No")
