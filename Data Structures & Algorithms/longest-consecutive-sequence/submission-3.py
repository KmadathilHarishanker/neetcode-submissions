class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        newSet = set(nums)
        maxCounter = 0
        counter = 0

        for val in sorted(newSet):
            if val - 1 in newSet:
                counter += 1
            else:
                counter = 1

            maxCounter = max(maxCounter, counter)

        return maxCounter