class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Holds each string from the list, with its letter decomposition
        strsLettersDict = {}

        # Gets all letter decompositions.
        for each in strs:
            lettersDict = {}
            for c in each:
                lettersDict[c] = lettersDict.get(c, 0) + 1

            strsLettersDict[each] = lettersDict

        # Holds sublists of anagrams.
        anagramList = []
        for word in strs:
            possibleAnagrams = strs.copy()
            possibleAnagrams.remove(word)

            for c in word:
                i = 0
                if len(possibleAnagrams) == 0:
                    break
                else:
                    while i < len(possibleAnagrams): 
                        if strsLettersDict[word][c] != strsLettersDict[possibleAnagrams[i]].get(c, 0):
                            possibleAnagrams.pop(i)
                        else:
                            i += 1
            
            possibleAnagrams.append(word)
            anagramList.append(possibleAnagrams)
            for each in possibleAnagrams:
                strs.remove(each)      
            
        
        return anagramList
