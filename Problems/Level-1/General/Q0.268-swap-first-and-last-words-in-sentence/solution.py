"""
Problem: Q0.268 - Swap First and Last Words in Sentence
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-25
Language: python
"""

s=input()
a=s.split()
a[0],a[-1]=a[-1],a[0]
print(" ".join(a))
