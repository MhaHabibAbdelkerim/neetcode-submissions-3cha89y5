class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        # Initializing the search space
        left_Ptr, right_Ptr = max(weights), sum(weights)

        while left_Ptr <= right_Ptr:
            # Picking the middle value as a candidate
            middle = (left_Ptr + right_Ptr) // 2

            total_weight, days_taken = 0, 1
            for i in range(len(weights)):
                if total_weight + weights[i] <= middle:
                    total_weight += weights[i]
                else:
                    days_taken += 1
                    total_weight = weights[i]

            if days_taken > days:
                left_Ptr = middle + 1
            else:
                right_Ptr = middle - 1

        return left_Ptr

