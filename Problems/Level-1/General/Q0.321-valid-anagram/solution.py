"""
Problem: Q0.321 - Valid Anagram
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-30
Language: python
"""

s=input().strip()
t=input().strip()
if sorted(s)==sorted(t):
  print("true")
else:
  print("false")
