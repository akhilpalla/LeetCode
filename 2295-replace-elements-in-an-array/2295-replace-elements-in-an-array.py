class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        d={}
        for i in range(len(nums)):
            d[nums[i]]=i
        for old,new in operations:
            index=d[old]
            nums[index]=new
            d[new]=index
            del d[old]
        return nums