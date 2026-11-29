
class Solution:
    def countSubIslands(self, grid1: List[List[int]], grid2: List[List[int]]) -> int:
        rows, cols = len(grid2), len(grid2[0])
        
        def dfs(r: int, c: int) -> bool:
            if r < 0 or r >= rows or c < 0 or c >= cols or grid2[r][c] == 0:
                return True
            
            grid2[r][c] = 0
            is_sub = grid1[r][c] == 1
            
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if not dfs(r + dr, c + dc):
                    is_sub = False
                    
            return is_sub
        
        count = 0
        for r in range(rows):
            for c in range(cols):
                if grid2[r][c] == 1 and dfs(r, c):
                    count += 1
                    
        return count
        