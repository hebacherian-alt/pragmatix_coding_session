
class Solution(object):
    def maxArea(self, heights):
        left = 0
        right = len(heights) - 1
        maxWater = 0
        while left < right:
            width = right - left
            height = min(heights[left], heights[right])
            area = width * height
            maxWater = max(maxWater, area)
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1

        return maxWater

heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]
obj = Solution()
print(obj.maxArea(heights))
