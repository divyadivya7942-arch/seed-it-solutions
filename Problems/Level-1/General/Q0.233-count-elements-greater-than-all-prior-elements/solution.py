"""
Problem: Q0.233 - Count Elements Greater Than All Prior Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-30
Language: python
"""

n=int(input().strip())
arr=list(map(int,input().split()))
count=1
max_so_far=arr[0]
for i in range(1,n):
  if arr[i]>max_so_far:
    count+=1
    max_so_far=arr[i]
print(count)
