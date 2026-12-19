class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        arrstr = ""
        i=0
        while arrstr != s and len(arrstr)<=len(s) and i<len(words):
            arrstr = arrstr+words[i]
            i += 1
        return arrstr == s
    
print(Solution().isPrefixString("ccccccccc",["c",'cc']))