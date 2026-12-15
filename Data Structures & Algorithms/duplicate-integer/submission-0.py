class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        map = {}
        for i,x in enumerate(nums):
            if x in map:
                return True
            else:
                map[x]=i
        return False
        