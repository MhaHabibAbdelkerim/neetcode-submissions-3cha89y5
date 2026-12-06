class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Initializing the search space
        left_Ptr, right_Ptr = 0, len(nums)-1

        while left_Ptr <= right_Ptr:
            middle = (left_Ptr + right_Ptr) // 2

            if nums[middle] == target:
                return middle
            elif nums[middle] > target:
                right_Ptr = middle - 1
            else:
                left_Ptr = middle + 1

        return -1 