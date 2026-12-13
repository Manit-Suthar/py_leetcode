class Solution:
    def replaceDigits(self, s: str) -> str:
        result = []
        for i,c in enumerate(s):
            if i%2 == 0:
                result.append(c)
            else:
                result.append(chr(ord(result[i-1])+int(c)))

        return "".join(result)
    
# class Solution:
#     def replaceDigits(self, s: str) -> str:
#         res = list(s)
#         for i in range(1, len(res), 2):
#             res[i] = chr(ord(res[i - 1]) + int(res[i]))
#         return "".join(res)

    
print(Solution().replaceDigits("a1b2c3d4e"))