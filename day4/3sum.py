
class Solution:
    def threeSum(self, nums):
        n = len(nums)
        result = set()
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):

                    if nums[i] + nums[j] + nums[k] == 0:
                        threeSumVar = tuple(sorted([
                            nums[i], nums[j], nums[k]
                        ]))

                        result.add(threeSumVar)

        return [list(t) for t in result]
nums = [-1, 0, 1, 2, -1, -4]
obj = Solution()
print(obj.threeSum(nums))
