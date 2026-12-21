from functools import lru_cache
class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n,m=len(s1),len(s2)

        @lru_cache(None)
        def f(i,j,d):
            if i==n and j==m:
                return d==0
            if i<n and s1[i].isdigit():
                v=0
                for k in range(i,min(i+3,n)):
                    if not s1[k].isdigit():
                        break
                    v=v*10+int(s1[k])
                    if f(k+1,j,d+v):
                        return True
            if j<m and s2[j].isdigit():
                v=0
                for k in range(j,min(j+3,m)):
                    if not s2[k].isdigit():
                        break
                    v=v*10+int(s2[k])
                    if f(i,k+1,d-v):
                        return True
            if d>0:
                return j<m and s2[j].isalpha() and f(i,j+1,d-1)
            if d<0:
                return i<n and s1[i].isalpha() and f(i+1,j,d+1)
            return i<n and j<m and s1[i].isalpha() and s2[j].isalpha() and s1[i]==s2[j] and f(i+1,j+1,0)    
        return f(0,0,0)        