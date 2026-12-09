
class Solution(object):
    def canJump(self, nums):
        n = len(nums)
        maxReach = 0

        for i in range(n):
            if i > maxReach:
                return False
            maxReach = max(maxReach, i + nums[i])
        return True
nums = [2, 3, 1, 1, 4]
obj = Solution()
result = obj.canJump(nums)
print(result)
