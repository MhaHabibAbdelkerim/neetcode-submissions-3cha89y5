# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        # Initializing the search space
        left_Ptr, right_Ptr = 1, n

        while left_Ptr <= right_Ptr:
            # Selecting middle value as candidate
            middle = (left_Ptr + right_Ptr) // 2
            # Guess
            num_guess = guess(middle)

            if num_guess == 0:
                return middle
            elif num_guess == -1:
                right_Ptr = middle - 1
            else:
                left_Ptr = middle + 1
                