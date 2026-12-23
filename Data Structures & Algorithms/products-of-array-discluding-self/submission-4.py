class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        pre = 1
        res = []

        for n in nums:
            prefix.append(pre)
            pre *= n
        
        pre = 1

        for i in range(len(nums) - 1, -1, -1):
            prefix[i] *= pre
            pre *= nums[i]
        
        return prefix