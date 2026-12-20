class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = []  # array of indicies
        hmap = {}   # hash map of nums and their indicies 
        for i in range(len(nums)):
            difference = target - nums[i]
            if difference in hmap:
                result.append(hmap[difference])
                result.append(i)
                return [hmap[difference], i]
            hmap[nums[i]] = i
    