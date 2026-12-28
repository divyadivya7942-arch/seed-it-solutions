"""
Problem: Q0.271 - Print Duplicate Characters in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-28
Language: python
"""

s="".join(input().lower().split())
d=[]
for c in s:
  if s.count(c)>1 and  c not in d:
      d.append(c)
print(*d)
