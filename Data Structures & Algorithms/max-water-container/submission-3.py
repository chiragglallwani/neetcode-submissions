class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        left, right = 0, n-1
        most_water = 0
        while left < right:
            current_water_holding = (right - left) * min(heights[right], heights[left])
            if current_water_holding > most_water:
                most_water = current_water_holding
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return most_water