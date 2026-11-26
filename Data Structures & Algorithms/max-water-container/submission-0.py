class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_water=0
        i=0
        j=len(heights)-1
        while i<=j:
            water=(j-i)*min(heights[i],heights[j])
            max_water=max(water,max_water)
            if heights[i]>heights[j]:
                j-=1
            else:
                i+=1
        return max_water 