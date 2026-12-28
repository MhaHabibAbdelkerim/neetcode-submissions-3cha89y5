class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Initialize a number set
        numberSet = set()

        for number in nums:
            # Case1: Duplicate found
            if number in numberSet:
                return True
            # Case2: No Duplicate found 
            else:
                numberSet.add(number)
        
        # Case3: No duplicate found at all
        return False