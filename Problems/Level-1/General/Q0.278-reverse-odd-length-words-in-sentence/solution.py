"""
Problem: Q0.278 - Reverse Odd Length Words in Sentence
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-28
Language: python
"""

words=input().split()
res=[]
for w in words:
  if len(w)%2==1:
    res.append(w[::-1])
  else:
    res.append(w)
print(*res)
