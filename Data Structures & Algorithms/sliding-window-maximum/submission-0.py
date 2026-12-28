import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # make a heap of size k of initial window
        # get the initial max
        # move window right and add right to heap
        # get the max, but if max is not in range pop

        heap = []
        for i in range(0, k):
            heapq.heappush(heap, (-nums[i], i))
        res = []
        res.append(-heap[0][0])

        l = 1
        r = k
        while r < len(nums):
            # add r to make a new window
            heapq.heappush(heap, (-nums[r], r))
            # check the new max in window
            while True:
                max_v = heap[0]
                # remove max if not in new window
                if max_v[1] < l:
                    heapq.heappop(heap)
                    continue
                # record max
                res.append(-max_v[0])
                break

            l += 1
            r += 1
        return res
