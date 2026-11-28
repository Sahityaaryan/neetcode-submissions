'''

3 minutes


stack --> 

adding. things into stack and [ 1, 2, 3. -- ] now we will pop the things if the first thing doesn't match with the poper then it's not good


'''

class Solution:

    def top(self, st:List[int])->int:
        return st[len(st)-1]

    def isValid(self, s: str) -> bool:
        st = []

        for ch in s:
            if ch == ')':
                if len(st) == 0 or self.top(st) != '(':
                    return False
                st.pop()
            elif ch == ']':
                if len(st) == 0 or self.top(st) != '[':
                    return False
                st.pop()
            elif ch == '}':
                if len(st) == 0 or self.top(st) != '{':
                    return False
                st.pop()
            else:
                st.append(ch)
        
        return len(st) == 0

            
                
         