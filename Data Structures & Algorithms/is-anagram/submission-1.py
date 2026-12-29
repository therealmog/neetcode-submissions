class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Letter followed by number of times
        sCounts = {}
        tCounts = {}

        # Converting to lowercase to avoid clashes with uppercase letters
        s = s.lower()
        t = t.lower()

        anagram = True

        if len(s) != len(t):
            anagram = False
        else:
            for each in s:
                if each in sCounts:
                    sCounts[each] += 1
                else:
                    sCounts[each] = 1
            
            for each in t:
                if each in tCounts:
                    tCounts[each] += 1
                else:
                    tCounts[each] = 1
            
            
            for each in sCounts:
                try:
                    if sCounts[each] != tCounts[each]:
                        anagram = False
                        break
                except KeyError:
                    anagram = False
                    break
        
        return anagram
