



'''


basic approach to solve this problem

1. 1->1
2 -> 2
3 -> 3

1-> 3
2 -> 1
3-> 5


frequency sorting and we have to have some marker to get the value out of frequency
[1,3]

1. to create a list of tuple and simply sort them
2. 


[1, 2,2, 3,3,3]  


list [3, 2] [max --> freq. -> 1 ]

min_freq-> num

1. having a hashmap for this maximum frequency count, freq[curr] > max_freq --> remove any number and put this one
    otherwise -> keep on going and register the frequency

    freq[curr] += 1
    if freq[curr] > max_freq :
        if curr not in tuple:
            remove least freq number (traversal is fixed here) and put this one and update max_freq = freq[curr]

2. 




took 15 minutes to find the right approach


12 minutes it's over --> coding part







'''
from heapq import heapify, heappush, heappop


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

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
            
        