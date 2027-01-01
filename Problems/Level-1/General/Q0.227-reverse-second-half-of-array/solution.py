"""
Problem: Q0.227 - Reverse Second Half of Array
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2027-01-01
Language: python
"""

n=int(input())
a=list(map(int,input().split()))
mid=n//2
a[mid:]=a[mid:][::-1]
print(*a)
