class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        self.count = 0
        self.rows = len(grid)
        self.cols = len(grid[0])
        self.visit = set()
        self.grid = grid

        for r in range(self.rows):
            for c in range(self.cols):
                 if self.grid[r][c] == "1" and (r, c) not in self.visit:
                    self.count += 1
                    self.dfs(r, c)

        return self.count

    def dfs(self, r, c):
        if r < 0 or r >= self.rows or c < 0 or c >= self.cols or self.grid[r][c] == "0" or (r, c) in self.visit:
            return 

        self.visit.add((r, c))

        self.dfs(r + 1, c)
        self.dfs(r - 1, c)
        self.dfs(r, c + 1)
        self.dfs(r, c - 1)