class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        # Initialize two hashmaps to count the occurences of
        # Each value in each string
        CounterS, CounterT = dict(), dict()

        # Count the occurence of each character in string s using a 
        # Hashmap
        for i in range(len(s)):
            CounterS[s[i]] = 1 + CounterS.get(s[i], 0)
        
        # Count the occurence of each character in string t using a
        # Hashmap
        for i in range(len(t)):
            CounterT[t[i]] = 1 + CounterT.get(t[i], 0)

        # Compare the two Counter hashmaps
        return CounterS == CounterT

        

     