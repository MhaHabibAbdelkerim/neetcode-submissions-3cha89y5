class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Initializing the search boundaries
        left_Ptr, right_Ptr = 0, len(nums)-1

        while left_Ptr <= right_Ptr:
            middle = (left_Ptr + right_Ptr) // 2

            # target is found
            if nums[middle] == target:
                return middle
            # middle is bigger than target
            elif nums[middle] > target:
                right_Ptr = middle - 1
            # middle is smaller than target
            else:
                left_Ptr = middle + 1
        
        # left_Ptr > right_Ptr: target not found
        return -1