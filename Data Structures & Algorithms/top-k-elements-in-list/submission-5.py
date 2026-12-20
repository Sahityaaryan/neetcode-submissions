



'''

one approach using min heap: 

heap = []
        heapify(heap)
        hashmap = {}

        for num in nums:
            hashmap[num] = 1+ hashmap.get(num,0)

        for num in hashmap.keys():
            heappush(heap,tuple([hashmap.get(num),num]))
            if len(heap) > k:
                heappop(heap)
        
        ans = []

        for tup in heap:
            ans.append(tup[1])
        
        return ans



# bucket sort:


approach: The process of bucket sort can be understood as a scatter-gather approach. Here, elements are first scattered into buckets then the elements in each bucket are sorted. Finally, the elements are gathered in order.

what points to the bucket sort: Collection of elements + associated scores + Top K requirement.


Whenever a problem asks for Top K elements and the values you're ranking have a bounded integer range, investigate whether buckets can replace sorting or a heap.



class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # Step 1: Calculate frequencies
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        # Step 2: Create frequency buckets
        bucket = [[] for _ in range(len(nums) + 1)]

        # Step 3: Group numbers by frequency
        for num, frequency in freq.items():
            bucket[frequency].append(num)

        # Step 4: Collect top K elements
        ans = []

        for i in range(len(bucket) - 1, 0, -1):
            for num in bucket[i]:
                ans.append(num)

                if len(ans) == k:
                    return ans

        return ans





# Main aim


Build the ability to recognize problem structures, derive suitable algorithms, prove why they work, and communicate trade-offs. That's what we should train.



'''
from heapq import heapify, heappush, heappop

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # Step 1: Calculate frequencies
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        # Step 2: Create frequency buckets
        bucket = [[] for _ in range(len(nums) + 1)]

        # Step 3: Group numbers by frequency
        for num, frequency in freq.items():
            bucket[frequency].append(num)

        # Step 4: Collect top K elements
        ans = []

        for i in range(len(bucket) - 1, 0, -1):
            for num in bucket[i]:
                ans.append(num)

                if len(ans) == k:
                    return ans

        return ans

        