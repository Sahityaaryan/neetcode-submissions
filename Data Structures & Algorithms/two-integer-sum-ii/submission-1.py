

'''
two sum b ut wihtout using hashmap ???

I can solve this in O(N^2) Time complexity but that not be efficient

okay so there is one more thing we can do is? 
we are using hashmap for finding the element with O(1) Tc but O(N) sc.
instead of that we can use the binary search with O(log(N)) TC since it's in non decreasing order




'''


class Solution:

    def bs(self,  nums: List[int], t:int) -> int:
        n = len(nums)
        l,r = 0,n-1

        while l <= r:
            mid = l + (r-l)//2

            if nums[mid] == t:
                return mid
            
            if nums[mid] > t:
                r = mid-1
            else:
                l = mid+1

        return -1





    def twoSum(self, nums: List[int], target: int) -> List[int]:

        for i,n in enumerate(nums):
            req_num = target-n
            req_ind = self.bs(nums,req_num)
            if req_ind != -1 and req_ind != i: 
                return [min(req_ind,i)+1, max(req_ind,i)+1]
            
        
        return [-1,-1]







        