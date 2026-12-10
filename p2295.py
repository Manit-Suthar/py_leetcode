class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        
        pos = {val: i for i, val in enumerate(nums)}

        for old, new in operations:
            idx = pos.pop(old)
            nums[idx] = new
            pos[new] = idx

        return nums

        
    
print(Solution().arrayChange([1,2,4,6],[[1,3],[4,7],[6,1]]))