

'''


how to solve this problem here?

- i can put a list put a map here

'''




class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mp:Dict[int, int] = {}

        for num in nums:
            if num in mp:
                return True
            mp[num] = 1
        
        return False


        