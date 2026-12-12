class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        largest = second_largest = 0
        for value in nums:
            magnitude = abs(value)
            if magnitude > largest:
                largest, second_largest = magnitude, largest
            elif magnitude > second_largest:
                second_largest = magnitude
        return largest * second_largest * 10**5
