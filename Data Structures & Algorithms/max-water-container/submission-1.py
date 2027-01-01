class Solution:
    def maxArea(self, heights: List[int]) -> int:

        k = 0
        j = len(heights) - 1
        maxHeight = 0

        while k < j:
            currHeight = (j - k) * min(heights[j], heights[k])

            if currHeight > maxHeight:
                maxHeight = currHeight
            
            if heights[k] < heights[j]:
                k += 1
            else:
                j -= 1
        
        return maxHeight