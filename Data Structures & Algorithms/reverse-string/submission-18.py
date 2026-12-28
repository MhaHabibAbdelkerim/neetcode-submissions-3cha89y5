class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """

        left_Ptr, right_Ptr = 0, len(s)-1

        while left_Ptr <= right_Ptr:
            # Swap the element at both indexes
            s[left_Ptr], s[right_Ptr] = s[right_Ptr], s[left_Ptr]
            # Move the left pointer
            left_Ptr += 1
            # Move the right pointer
            right_Ptr -= 1

        