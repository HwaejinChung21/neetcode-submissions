class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers) - 1

        while l < r:
            some = numbers[l] + numbers[r]

            if l < r and some == target:
                return [l + 1, r + 1]

            if l < r and some > target:
                r -= 1

            if l < r and some < target:
                l += 1
