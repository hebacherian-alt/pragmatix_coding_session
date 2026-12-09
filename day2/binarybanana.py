class Solution:
    def minEatingSpeed(self, bunches, h):

        left = 1
        right = max(bunches)

        while left < right:
            mid = (left + right) // 2

            hours = 0
            for bunch in bunches:
                hours += (bunch + mid - 1) // mid

            if hours <= h:
                right = mid
            else:
                left = mid + 1

        return left
                 
            
              
     