class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0])
        self.maxArea = 0
        self.visit = set()

        for r in range(self.rows):
            for c in range(self.cols):
                if self.grid[r][c] == 1 and (r, c) not in self.visit:
                    area = self.dfs(r, c)
                    self.maxArea = max(self.maxArea, area)

        return self.maxArea
    
    def dfs(self, r, c):
        if r < 0 or r >= self.rows or c < 0 or c >= self.cols or self.grid[r][c] == 0 or (r, c) in self.visit:
            return 0
        
        self.visit.add((r, c))

        up = self.dfs(r - 1, c)
        down = self.dfs(r + 1, c)
        left = self.dfs(r, c - 1)
        right = self.dfs(r, c + 1)

        return 1 + left + right + up + down

