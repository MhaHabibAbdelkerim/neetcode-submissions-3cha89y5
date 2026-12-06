class Solution:
    def search(self, nums: List[int], target: int) -> int:
       # Initializing the search boundaries
       left_Ptr, right_Ptr = 0, len(nums)-1 

       while left_Ptr <= right_Ptr:
        # Take the middle number as a candidate
        middle = (left_Ptr + right_Ptr) // 2
        
        # Case1: The target has been found
        if nums[middle] == target:
            return middle
        # Case2: The candidate is larger than the target
        elif nums[middle] > target:
            right_Ptr = middle - 1
        # Case3: The candidate is smaller than the target
        else:
            left_Ptr = middle + 1
        
       # Case4: The target has not been found at all
       return -1