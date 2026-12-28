class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Initialize the search space
        left_Ptr, right_Ptr = 0, len(nums)-1

        while left_Ptr <= right_Ptr:
            # Choosing the middle as a candidate
            middle = (left_Ptr + right_Ptr) // 2

            # Target is found
            if nums[middle] == target:
                return middle
            # Candidate is greater than the target
            elif nums[middle] > target:
                right_Ptr = middle - 1
            # Candidate is smaller than the target
            else:
                left_Ptr = middle + 1

        return -1

   