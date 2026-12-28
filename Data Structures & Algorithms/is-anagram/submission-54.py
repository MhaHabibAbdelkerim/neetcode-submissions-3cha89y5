class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        # Initialize two hashmaps to count the occurences of
        # Each value in each string
        CounterS, CounterT = dict(), dict()

        # Count the occurences of each character in string s and t
        for i in range(len(s)):
            CounterS[s[i]] = 1 + CounterS.get(s[i], 0)
            CounterT[t[i]] = 1 + CounterT.get(t[i], 0)

        # Compare the two Counter hashmaps
        return CounterS == CounterT

        

     