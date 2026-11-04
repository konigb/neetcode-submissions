class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # check same size
        # build char count for s1 and first window in s2
        # check for num of matches
        # move window by 1 each time and check for matches
        if len(s1) > len(s2):
            return False
        count1, count2 = [0]*26, [0]*26

        for i in range(len(s1)):
            index1 = ord(s1[i]) - ord("a")
            index2 = ord(s2[i]) - ord("a")
            count1[index1] += 1
            count2[index2] += 1
        
        matches = 0
        for i in range(26):
            matches += (1 if count1[i] == count2[i] else 0)
        
        l = 0
        for r in range(len(s1), len(s2)):
            if matches == 26:
                return True
            
            index = ord(s2[r]) - ord("a")
            count2[index] += 1

            if count1[index] == count2[index]:
                matches += 1
            elif count1[index] + 1 == count2[index]:
                matches -= 1
            
            index = ord(s2[l]) - ord("a")
            count2[index] -= 1

            if count1[index] == count2[index]:
                matches += 1
            elif count1[index] - 1 == count2[index]:
                matches -= 1
            l += 1
        return matches == 26




