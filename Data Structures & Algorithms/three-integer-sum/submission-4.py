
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
        ans = []

        for i in range(n):
            num = nums[i]
            l,r = i+1,n-1
            t = -1*num

            if i-1>-1 and num == nums[i-1]:
                continue

            # two sum approach
            while l<r:
                sum = nums[l] + nums[r]

                if sum == t:
                    ans.append([nums[i], nums[l], nums[r]])
                    l+=1
                    r -= 1
                    while l < r and nums[l] == nums[l-1]:
                        l+=1
                    while r > l and nums[r] == nums[r+1]:
                        r -= 1
                    
                elif sum > t:
                    r -= 1
                else:
                    l +=1

        return list(ans)


