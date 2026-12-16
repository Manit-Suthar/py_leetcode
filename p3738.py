from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        left = [1]*n
        right = [1]*n
        for i in range(1,n):
            if nums[i]>=nums[i-1]:
                left[i]=left[i-1]+1
        for i in range(n-2,-1,-1):
            if nums[i]<=nums[i+1]:
                right[i]=right[i+1]+1
# Baseline: longest valid subarray without changing anything
        ans = max(left)
        
        # Step 2: Pretend we replace nums[i] for every index i
        for i in range(n):
            if i == 0:
                # Replace first element to match nums[1]
                ans = max(ans, 1 + right[1])
            elif i == n - 1:
                # Replace last element to match nums[n - 2]
                ans = max(ans, left[n - 2] + 1)
            else:
                if nums[i - 1] <= nums[i + 1]:
                    # Bridge both sides by replacing nums[i] with a value between them
                    ans = max(ans, left[i - 1] + 1 + right[i + 1])
                else:
                    # Cannot bridge; extend whichever side is longer by 1
                    ans = max(ans, max(left[i - 1], right[i + 1]) + 1)
                    
        return ans
    
print(Solution().longestSubarray([1,2,3,1,2]))