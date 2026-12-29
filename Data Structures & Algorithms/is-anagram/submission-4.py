class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else:   # they have same length
            sDict = {}
            tDict = {}
            dicts = [sDict,tDict]
            words = [s,t]

            for i in range(2):
                for each in words[i]:
                    try:
                        dicts[i][each] += 1
                    except KeyError:
                        dicts[i][each] = 1
            
            for each in sDict:
                try:
                    if sDict[each] != tDict[each]:
                        return False    # not the same number of a particular character.
                except KeyError:
                    return False    # some letter from s doesn't exist in t.
            
            # passes same no. of occurrences test, same length test, same individual characters.
            return True
                   