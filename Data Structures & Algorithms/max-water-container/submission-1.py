
'''
I took 13 minutes to understand and come with an approach
coded and submitted it in 16.37 minutes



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

            max_area = max(area, max_area)

            if h2 > h1:
                l+=1
            else:
                r-=1

        return max_area
            


# follow up questions

'''
follow-up: "Can you mathematically prove that you are safe to discard the current left boundary? In other words, why can no container using this left boundary produce a better answer than the current area?"



My:


it's simply because in this question the area is depending upon two things, height and width now width is a certain thing as much as well move our pointer closer it will decrease but the height is a variable thing, so now the area is proportional to the maximum height of the minimu height wall out of two walls we have so, we have to maximize the smallest hieght we currently have and that's why we are moving our left pointer in this case 


correct:

https://chatgpt.com/s/t_6b33b3d6173481918c0d213438fccaa1


'''


