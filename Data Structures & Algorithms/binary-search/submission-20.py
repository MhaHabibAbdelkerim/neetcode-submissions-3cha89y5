class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Initialize the left and right boundaries
        Left_Ptr, Right_Ptr = 0, len(nums)-1

        while Left_Ptr <= Right_Ptr:
            # Middle candidate
            middle = (Left_Ptr + Right_Ptr) // 2
            # Middle candidate is the answer
            if nums[middle] == target:
                return middle
            # The number is too big
            elif nums[middle] > target:
                Right_Ptr = middle - 1
            # The number is too small
            else:
                Left_Ptr = middle + 1
        # Return -1 when answer not found  
        return -1