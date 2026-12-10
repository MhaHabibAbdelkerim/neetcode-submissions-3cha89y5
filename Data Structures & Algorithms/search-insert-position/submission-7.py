class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        # Initializing the search space
        left_Ptr, right_Ptr = 0, len(nums)-1

        while left_Ptr <= right_Ptr:
            # Picking middle value as candidate
            middle = (left_Ptr + right_Ptr) // 2

            # The target is found
            if nums[middle] == target:
                return middle
            # Candidate is larger than the target
            elif nums[middle] > target:
                right_Ptr = middle - 1
            # Candidate is smaller than the target
            else:
                left_Ptr = middle + 1
        
        # Return the first valid position
        return left_Ptr