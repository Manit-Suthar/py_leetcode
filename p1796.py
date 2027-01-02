# class Solution:
#     def secondHighest(self, s: str) -> int:
#         arr = []
#         for c in s :
#             if ord(c)>47 and ord(c)<58 and int(c) not in arr:
#                 arr.append(int(c))
#         arr.sort()
#         return arr[-2] if len(arr)>1 else -1

class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1
        for c in s:
            if c.isdigit():
                d = int(c)
                if d > first:
                    second, first = first, d
                elif second < d < first:
                    second = d
        return second

print(Solution().secondHighest("dfa411211afd"))