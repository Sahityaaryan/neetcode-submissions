

'''
I have to find a string with duplicate characters

I will create a window and will monitor the maximum length of the window got so far while traversing


have to bear a map

lead and lag 

lead will go ahead until it steps on a char which is already present (using map to point the presence)
 or we can have a list and will simply remove the element from it?

 6 mins -- 7 secons

abcb


'''


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        lag,wind = 0,0
        mp = set()

        for lead in range(len(s)):
            ch = s[lead]

            # check
            while (lag < len(s)) and (ch in mp):
                mp.remove(s[lag])
                lag+=1
            
            wind = max(wind, lead-lag+1)
            mp.add(ch)

        return wind

        