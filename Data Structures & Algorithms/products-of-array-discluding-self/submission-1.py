class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = [1] * len(nums)

        acc = 1

        for i in range(len(nums)):
            result[i] = acc
            acc = acc * nums[i]
        
        acc = 1

        for i in range(len(nums) - 1, -1, -1):
            result[i] = acc * result[i]
            acc = acc * nums[i]
        
        return result
