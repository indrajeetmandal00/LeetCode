class Solution:
    def minimumPushes(self, word: str) -> int:
        cnt={}
        for c in word:
            cnt[c]=cnt.get(c,0)+1
        f=sorted(cnt.values(), reverse=True)
        res=0
        for i in range(len(f)):
            res+=f[i]*(i//8+1)
        return res                        