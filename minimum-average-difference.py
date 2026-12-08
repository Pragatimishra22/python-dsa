class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        prefix = 0
        best_difference = float("inf")
        best_index = 0
        n = len(nums)

        for i, value in enumerate(nums):
            prefix += value
            left_average = prefix // (i + 1)
            right_count = n - i - 1
            right_average = (total - prefix) // right_count if right_count else 0
            difference = abs(left_average - right_average)

            if difference < best_difference:
                best_difference = difference
                best_index = i

        return best_index
