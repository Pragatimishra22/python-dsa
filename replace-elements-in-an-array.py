class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        position = {value: i for i, value in enumerate(nums)}
        for old, new in operations:
            i = position.pop(old)
            nums[i] = new
            position[new] = i
        return nums
