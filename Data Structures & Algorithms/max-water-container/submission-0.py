
'''
I took 30 minutes to use my thing here



'''


class Solution:
    def maxArea(self, h: List[int]) -> int:

        # I should write my code here only
        n = len(h)
        l,r = 0, n-1

        max_area = 0
        

        while r>l:
            h1,h2 = h[l], h[r]
            h_eff = min(h1,h2)
            wid = r-l

            area = h_eff*wid

            print(area)

            max_area = max(area, max_area)

            if h2 > h1:
                l+=1
            else:
                r-=1

        return max_area
            