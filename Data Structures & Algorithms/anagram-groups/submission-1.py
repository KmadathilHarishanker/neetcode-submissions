class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagrams = defaultdict(list)  

        for val in strs:
            sortedVal = "".join(sorted(val))
            anagrams[sortedVal].append(val)
        
        return list(anagrams.values())


        



        


        