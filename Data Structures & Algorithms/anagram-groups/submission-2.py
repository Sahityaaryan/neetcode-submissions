
'''
my approach here:

1. def hash(str) -> int
2. map let say mp  (int -> List[str])

3. traverse through the list: find the hash of each str and then check its hash
and then I will look for this hash in the mp 

if present -> append the new string into list
if not -> create this mapping with this list


-------------------- optimal approach here -------


I have to do a very simple thing here and which is simply we have to make a frequence list of the characters in a particular string as a key for mapping the other anagrams


Note :-> one more important note --> A Python list is unhashable because it is mutable, whereas a tuple is hashable because it is immutable.


Note -> defaultdict() : you don't have to manually initialize a key before inserting or updating its value.


'''


class Solution:

    # def hash(self, s:str) -> int:
    #     hsh = 0
    #     mult = 1
    #     for ch in s:
    #         hsh += ord(ch)
    #         mult *= ord(ch)
    #     return hsh*mult



    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        mp = defaultdict(list) # you don't have to manually initialize a key before inserting or updating its value.

        for st in strs:
            count = [0]*26
            for ch in st:
                count[ord(ch)-ord('a')] += 1
            mp[tuple(count)].append(st)

        # return mp.values() ---> it's wronng because it's just a view of list nothing else

        return list(mp.values()) # --> this is now we converted the view into a list
            

        


    




            


        
            



        