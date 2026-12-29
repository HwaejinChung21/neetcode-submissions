class Solution:
    def trap(self, height: List[int]) -> int:
        maxLeft = [0] * len(height)
        maxRight = [0] * len(height)
        maxL = 0
        maxR = 0
        maxWater = 0

        for i in range(len(height)):
            maxLeft[i] = maxL

            if height[i] > maxL:
                maxL = height[i]

        for i in range(len(height) - 1, -1, -1):
            maxRight[i] = maxR

            if height[i] > maxR:
                maxR = height[i]
        
        for i in range(len(height)):
            potential = min(maxLeft[i], maxRight[i]) - height[i]

            if potential > 0:
                maxWater += potential

        return maxWater

