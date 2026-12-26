class Solution:
    def maxArea(self, heights: List[int]) -> int:
        best = 0 
        L = 0 
        R = len(heights) -1 

        while L < R:
            height = min(heights[L], heights[R])
            weidth = R - L 
            water = height * weidth 

            if water > best:
                best = water 
            
            if heights[L] > heights[R]:
                R-=1
            else:
                L+=1
        return best 
        