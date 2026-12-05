'''

two sum->


isn't two sum like finding a perfect number or target number


target = target - curr num 

??

nowhere mentioned it is sorted so I can't take the chance for it now what I can do here


enumerate() returns an enumerate object that produces index-value pairs (tuples).


'''

class Solution:

    def bs(self, nums: List[int], t: int) -> int:
        n = len(nums)
        l,r = 0,n-1

        while r>l:
            mid = l + (r-l)//2
            

            if nums[mid] == t:
                return mid
            elif nums[mid] > t:
                r = mid-1
            else:
                l = mid+1

        return -1



    def twoSum(self, nums: List[int], target: int) -> List[int]:

        n = len(nums)

        # for i in range(n):
        #     t = target - nums[i]
        #     for j in range(i+1, n):
        #         if t == nums[j]:
        #             return [i,j]

        # return [-1,-1]

        # ------------- second solution

        # mp: dict[int, int] = {}

        # for i in range(n):
        #     mp[nums[i]] = i

        # for i in range(n):
        #     num = nums[i]
        #     if target-num in mp and i != mp[target-num]:
        #         return [i, mp[target-num]] 

        # return [-1,-1]

        prevMap = {} # val: index

        for i, n in enumerate(nums):
            diff = target-n
            if diff in prevMap:
                return [prevMap[diff], i]
            prevMap[n] = i
            
        return [-1,-1]


        



        
        