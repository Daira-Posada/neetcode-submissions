class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # O(n)
        return not(len(set(nums)) == len(nums))
        