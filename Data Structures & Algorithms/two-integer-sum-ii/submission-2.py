

'''
two sum b ut wihtout using hashmap ???

I can solve this in O(N^2) Time complexity but that not be efficient

okay so there is one more thing we can do is? 
we are using hashmap for finding the element with O(1) Tc but O(N) sc.
instead of that we can use the binary search with O(log(N)) TC since it's in non decreasing order


solved in 14 mins


But this is still TC: O(N * logN)

# Optimal appraoch

TC: O(N), sc: (1)

we cna have two pointers here one at the front and one at the last so suppose if joing those two pointers value gave me some number which is:

sum > target:
    have to reduce the right pointer
sum < target:
    have to increase the left pointer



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

        # O(N)
        n = len(nums)

        l,r = 0, n-1

        while l < r:
            sum = nums[l] + nums[r]
            if sum == target:
                return [l+1,r+1]
            if sum > target:
                r -= 1
            else:
                l += 1
        
        return [-1,-1]



        ## O(Nlog(N))

        # for i,n in enumerate(nums):
        #     req_num = target-n
        #     req_ind = self.bs(nums,req_num)
        #     if req_ind != -1 and req_ind != i: 
        #         return [min(req_ind,i)+1, max(req_ind,i)+1]
            
        
        # return [-1,-1]







        