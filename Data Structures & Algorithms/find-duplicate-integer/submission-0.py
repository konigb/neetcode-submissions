class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        hashset = set()

        for n in nums:
            if n not in hashset:
                hashset.add(n)
            elif n in hashset:
                return n