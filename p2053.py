# from collections import Counter

# class Solution:
#     def kthDistinct(self, arr, k: int) -> str:
#         c = Counter(arr)
#         for v in arr:
#             if c[v] == 1:
#                 k -= 1
#                 if k == 0:
#                     return v
#         return ""

# class Solution:
#     def kthDistinct(self, arr: list[str], k: int) -> str:
#         distinct = []
#         seen = set()  # 1. Track everything seen so far
        
#         for i in arr:
#             if i not in seen:         # 2. Only append if truly brand new
#                 seen.add(i)
#                 distinct.append(i)
#             elif i in distinct:       # 3. Remove only on the 2nd occurrence
#                 distinct.remove(i)
                
#         if k <= len(distinct):
#             return distinct[k - 1]
#         else:
#             return ""


class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        counts = {}
        for s in arr:
            counts[s] = counts.get(s, 0) + 1
            
        for s, count in counts.items():
            if count == 1:
                k -= 1
                if k == 0:
                    return s
                    
        return ""
 
print(Solution().kthDistinct(["a","b","a"],3))