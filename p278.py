BAD_VERSION = 4
def isBadVersion(version: int) -> bool:
    return version >= BAD_VERSION
class Solution:
    def firstBadVersion(self, n: int) -> int:
        low, high = 1, n
        ans = n
        
        while low <= high:
            mid = low + (high - low) // 2
            
            if isBadVersion(mid):
                ans = mid
                high = mid - 1
            else:
                low = mid + 1
                
        return ans
    
print(Solution().firstBadVersion())