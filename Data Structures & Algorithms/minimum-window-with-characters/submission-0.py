from collections import defaultdict
import math
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "": 
            return ""

        countT = defaultdict(int)
        for c in t:
            countT[c] += 1

        need = len(countT)
        have = 0

        window = defaultdict(int)

        res = [-1, -1]
        resLen = math.inf 

        l = 0
        r = 0
        while r < len(s):
            c = s[r]
            window[c] += 1
            if window[c] == countT[c]:
                have += 1
            
            while have == need:
                Len = r - l + 1
                if Len < resLen:
                    resLen = Len
                    res[0] = l
                    res[1] = r
                c = s[l]
                window[c] -= 1
                if window[c] < countT[c]:
                    have -= 1
                l = l + 1
            
            r = r + 1
        if resLen == math.inf:
            return ""
        c = ""
        for i in range(res[0], res[1]+1):
            c += s[i]
        return c

        