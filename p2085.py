from collections import Counter
class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        c1 = Counter(words1)
        c2 = Counter(words2)
        count = 0
        for c in c1:
            if c1[c] == 1 and c2[c] == 1:
                count += 1

        return count
    
print(Solution().countWords(["a","ab"],["a","a","a","ab"]))