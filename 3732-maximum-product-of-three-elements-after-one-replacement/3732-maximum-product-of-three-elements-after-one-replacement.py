class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        nums = sorted(nums, key = lambda x: abs(x))
        prod = 1
        for i in range(1,3):
            prod *= nums[-i]
        return max(prod*(-10**5), prod*(10**5))

        