class Solution:
    def singleNumber(self, nums):
        #your code goes here
        ans = 0
        for num in nums:
            ans ^= num
        return ans