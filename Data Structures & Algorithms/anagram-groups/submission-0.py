class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        #create a frequency counter for each list element.
        #if two strings have the same hashmaps group them together
        #hashmap 1: key  = character value = frequence
        #hashamp 2: key is some sort of hashmap where 
        # {{a:1, b:1, c:1}, [[abc], [cba]]
        
        #lopp through the strings create a key and append 
        ##countC = {} dont inittialize here than it accumaltes for all strings

        mainMap = {}
        for i, word in enumerate(strs):
            countC = {} #initializing here means it resets for each strng
            for j, char in enumerate(word):
                countC[char] = countC.get(char, 0) + 1
            #at this point each frequency counter of a particular  string is populated

            signature = tuple(sorted(countC.items()))

               # mainMap[signature] = mainMap.get(signature, []).append(word)
            if signature not in mainMap:
                mainMap[signature] = []

            mainMap[signature].append(word)
                    

        #print values in main map. need to return list of lists.

        output = []

        for value in mainMap.values():
            #["act", "cat"]
            output.append(value)

        return output
            # 
            

