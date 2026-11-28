
'''

1. I will simply mult all the elements
2. in the second traversal I will divide the mult with the current numbers


m = 1

traverse -> the value of mult at my place

[1,2,3,4,6]

mult = 1

for i in len(nums):
    pre[i] = mult
    mult *= nums[i]

mult = 1

for i in range(-1, len(nums), -1):
    suff[i] = mult
    mult *= nums[i]

ans = pre[i] * suff[i]


pre = [1,-1,0,0,0]
suff = [0,6,6,3,1]

ans = [0, -6, 0,0,0]

'''

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        ans: list[int] = []
        pre: list[int] = [1]*len(nums)
        suff: list[int] = [1]*len(nums)
        mult = 1

        for i in range(len(nums)):
            pre[i] = mult
            mult = mult * nums[i]

        mult = 1

        for i in range(len(nums)-1, -1, -1):
            suff[i] = mult
            mult = mult * nums[i]

        for i in range(len(nums)):
            ans.append(pre[i] * suff[i])
    
        return ans

        