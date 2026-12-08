class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_nums = {}
        for i in range(len(nums)):
            num_2 = target - nums[i]
            if num_2 in hash_nums:
                return [hash_nums[num_2], i]
            hash_nums[nums[i]] = i
            
                
        