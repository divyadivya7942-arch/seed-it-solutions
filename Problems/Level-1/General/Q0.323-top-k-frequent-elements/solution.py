"""
Problem: Q0.323 - Top K Frequent Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-31
Language: python
"""

n=int(input().strip())
nums=list(map(int,input().split()))
k=int(input().strip())
freq={}
for num in nums:
  freq[num]=freq.get(num,0)+1
sorted_nums=sorted(freq,key=freq.get,reverse=True)
print(*sorted_nums[:k])
