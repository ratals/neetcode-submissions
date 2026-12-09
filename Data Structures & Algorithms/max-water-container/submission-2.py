class Solution:
    def maxArea(self, heights: List[int]) -> int:

        maxArea=0
        i, j = 0, len(heights)-1

        while i < j:

            area = min(heights[i], heights[j]) * (j-i)

            if heights[i] < heights[j]:
                i +=1
            elif heights[i] > heights[j]:
                j -= 1
            else:
                i += 1
                j -=1

            if maxArea < area:
                maxArea = area
        return maxArea
         

        