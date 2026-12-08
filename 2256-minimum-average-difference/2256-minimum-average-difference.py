class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        if n==1:return 0
        ssum=sum(nums)-nums[0]
        psum=nums[0]
        ind,mi=0,abs(nums[0]-(ssum//(n-1)))
        for j in range(1,n):
            psum+=nums[j]
            ssum-=nums[j]
            if j<n-1:
                tm=abs((psum//(j+1))-(ssum//(n-j-1)))
            else:
                tm=psum//n
            if tm<mi:
                ind=j
                mi=tm
        return ind

        