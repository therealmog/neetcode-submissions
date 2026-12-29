class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Correct solution: 
        # We have a list for each word, with each element corresponding to a letter of the alphabet.
        # Fill this with 26 zeros to start with.
        # For each letter we encounter, we increment the letter count in the list. We get the correct letter using the ord() function and subtracting the value of ord("a") (essentially an offset value).
        # Finally, we turn that list into a string and add the anagram to a hashmap at that key.

        anagrams = {}

        for each in strs:
            chars = [0] * 26
            for c in each:
                chars[ord(c)-ord("a")] += 1
            
            if str(chars) in anagrams:
                anagrams[str(chars)].append(each)
            else:
                anagrams[str(chars)] = [each]

        return [anagrams[x] for x in anagrams]