
'''

so here is the approach we can think of it is?  -- 12:20

1. sort them and drive the sliding windows - O(n + nlogN) only


But i have to do it under the O(n) only how can I do it?



what would be my brute force approach?

 can i ask a simple question while traversing each elements?

 do you have anything smaller greater here? 

2. approach 2


I will simply traverse the array can ask question okay so how many consecutive you got so far or simply whether they exist or not. so you can use the hashmap to store the occurence of them that;s okay but the problem is the constraints::

-10^9 <= nums[i] <= 10^9

we could have to go (nums[i]) times in a loop so suppose what would be the case here: [1, 10^9]

it will take a lot of time





my another approach would fail for this particular case like -->


my approach -> we have to first make an hash map here which can be storing the existence of each number of an array, and then I will traverse the array for the second time and that time i. can simpley


check whether nums[i]-1 exists? , nums[i]-2 exists? and will start adding up the number of the consecutive numbers but here we again have a problem! 


see the constraints is this will take  O(N + N*(N-1)) as a time complexity ? is it good?


[1,2,3............., 100000]



---- next approach which we have to find here


okay new approach again I will be having only one hashmap and there we would be processing things like this:


2-> -1
20-> -1
..........

see -1 will represent that the number is present but it;s not visited yet so I will simply

traverse with each element

2-> 1 (1+  and (2-1) doesn't exist)
20 -> 1 (1+ and (20-1) doesn't exist)
4 -> -1 ( 1 + (4-1) is -1 means not visited so +1, now 4-2(it's visited means for this number we have tried to get the consecutive but since it was nlt even exisiting in the array so we are not having -1 but 1) so we will add the value it has 1) => 3
10 -> -1
3 -> (it's not visited itself so 1, (3-1) that's visited so will simply add it's value + 1) -=> 2
4 -> it's visited so we will copy it's value -> 3
5 -> it's not visited so  1+ (5-1) is visited so 3 => 4

and in the entire traversal we will simply checkfor the maximum lenght found so far so yeah this would be win win situation 

my solution:



class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        isv = {}
        max_cons_len = 0

        for num in nums:
            isv[num] = isv.get(num,-1)


        for num in nums:
            cons_num = isv[num]

            if cons_num == -1: # not yet visited
                next_num = num-1
                total_cons_num = 1
                while isv.get(next_num):
                    if isv.get(next_num) == -1:
                        total_cons_num += 1
                    else:
                        total_cons_num += isv.get(next_num)
                        break
                    next_num -= 1
                isv[num] = total_cons_num
            
            max_cons_len = max(max_cons_len, isv[num])

        
        return max_cons_len


# Optimized solution. ---- by the tutor itself. 

-> here even though we are having the inner loop it won't run N times for another element because we are looking for the start of the consecutive numbers only which are very few so it's complexity will be O(N)


'''


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        longest = 0

        for n in num_set:
            # check if its start of a sequence or not

            if (n-1) not in num_set:
                length = 0
                while (n+length) in num_set:
                    length += 1
                longest = max(length, longest)

        return longest











        