# here my approach says using the two pointers approach

'''
left -> start
right -> end

I will simply start comparision and it will stop at here l == len(num)//2

[1,2,3,4,5]

11:13 start writing the code

'''


class Solution:
    def isPalindrome(self, s: str) -> bool:

        l = 0
        n = len(s)
        r = n-1

        while l < r:
            while l < r and not str(s[l]).isalnum():
                l+=1
            while r > l and not str(s[r]).isalnum():
                r-=1
            
            if str(s[l]).lower() != str(s[r]).lower():
                return False
            l+=1
            r-=1
        
        return True

