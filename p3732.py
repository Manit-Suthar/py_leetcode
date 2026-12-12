from typing import List
import heapq

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        top2 = heapq.nlargest(2,(abs(x) for x in nums))
        return top2[0]*top2[1]*100000
# class Solution:
#     def maxProduct(self, nums: List[int]) -> int:
#         first = second = 0
#         for x in nums:
#             val = abs(x)
#             if val > first:
#                 second = first
#                 first = val
#             elif val > second:
#                 second = val
#         return first * second * 100000

print(Solution().maxProduct([0,10,0,-1]))