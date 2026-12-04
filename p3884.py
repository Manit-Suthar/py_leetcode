class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i = 0 
        while i <= len(s)-i-1:
            if s[i] == s[len(s)-i-1]:
                return i
            else:
                i+=1
        return -1
    
print(Solution().firstMatchingIndex("abcdab"))