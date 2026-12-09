
class Solution:
    def climbStairs(self, n):
        if n == 0 or n == 1:
            return 1
        else:
            return self.climbStairs(n-1) + self.climbStairs(n-2)

obj = Solution()
print(obj.climbStairs(4))
