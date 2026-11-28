class Solution:

    def top(self, st:List[List[int]]) -> int:
        tp = st[len(st)-1]
        return tp[0]

    def dailyTemperatures(self, temp: List[int]) -> List[int]:
        n = len(temp)
        res = [0]*n
        st: List[List[int]] = []

        for i in range(n):
            curr = temp[i]

            while len(st) > 0 and self.top(st) < curr:
                tp = st[len(st)-1]
                res[tp[1]] = i-tp[1]
                st.pop()

            st.append([curr,i])


        return res

