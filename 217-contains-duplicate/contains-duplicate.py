class Solution(object):
    def containsDuplicate(self, nums):
        s=set(nums)
        return False if len(nums)==len(s) else True
