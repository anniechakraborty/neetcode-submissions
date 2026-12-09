class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        parsed = {}
        for i in range(len(nums)):
            if nums[i] in parsed:
                parsed[nums[i]] += 1
            else:
                parsed[nums[i]] = 1
        parsed = dict(sorted(parsed.items(), key=lambda item: item[1], reverse=True))
        return list(parsed.keys())[:k]