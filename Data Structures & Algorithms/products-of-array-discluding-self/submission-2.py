class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix, postfix, = [], []
        pre, post = 1, 1
        res = []

        for n in nums:
            prefix.append(pre)
            pre *= n

        for i in range(len(nums) - 1, -1, -1):
            postfix.append(post)
            post *= nums[i]

        postfix = postfix[::-1]

        for i in range(len(nums)):
            res.append(prefix[i] * postfix[i])

        return res