class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # first we will check if length of both strings are same
        # if the length is different, they cannot be anagrams
        if len(s) != len(t):
            return False

        # initialise empty dictionaries (hashmap) to count frequencies
        # we will use frequency map for this problem
        count_s = {}
        count_t = {}

        # we will traverse through both the strings
        # we will map the frequency of each character in new dictionaries
        # we will use .get(ch, 0) + 1 method

        for character in s:
            count_s[character] = count_s.get(character, 0) + 1

        for character in t:
            count_t[character] = count_t.get(character, 0) + 1

        # check if both the maps are equal
        return count_s == count_t
        