class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        
        origin = image[sr][sc]

        if origin == color:
            return image

        def dfs(r, c):
            if r >= len(image) or c >= len(image[0]) or r < 0 or c < 0 or image[r][c] != origin:
                return
            image[r][c] = color
            
            dirs = [(1,0), (0,1), (-1,0), (0,-1)]

            for dr, dc in dirs:
                dfs(dr+r, dc+c)
        
        dfs(sr, sc)
    
        return image
        