
'''


so it means that the sum of 3 should be zero so this is a two sum problem only

a + b + c = 0, so a + b = -c

so it's somethink like two sum in a loop of 0->n-1

first attempt -> 14.35


'''




class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()
        n = len(nums)
        ans = set()

        for i in range(n):
            num = nums[i]
            l,r = i+1,n-1
            t = -1*num

            # two sum approach
            while l<r:
                sum = nums[l] + nums[r]

                if sum == t:
                    ans.add(tuple([nums[i], nums[l], nums[r]]))

                if sum > t:
                    r -= 1
                else:
                    l +=1

        return list(ans)


