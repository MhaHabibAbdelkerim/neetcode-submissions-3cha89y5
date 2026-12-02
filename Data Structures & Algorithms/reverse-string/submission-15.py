class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        Left_Ptr, Right_Ptr = 0, len(s)-1

        while Left_Ptr <= Right_Ptr:
            s[Left_Ptr], s[Right_Ptr] = s[Right_Ptr], s[Left_Ptr]
            Left_Ptr, Right_Ptr = Left_Ptr + 1, Right_Ptr - 1

        