class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set()
        longest = 1

        if len(nums) == 0:
            return 0

        for n in nums:
            numSet.add(n)

        for n in numSet:
            if n - 1 not in numSet:
                count = 1

                while (n + 1) in numSet:
                    count += 1
                    n += 1
                
                longest = max(longest, count)

        return longest
