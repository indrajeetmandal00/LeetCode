from bisect import bisect_left, bisect_right
class Solution:
    def maxActiveSectionsAfterTrade(self, s: str, queries: List[List[int]]) -> List[int]:
        n=len(s)
        pre=[0]*(n+1)
        for i in range(n):
            pre[i+1]= pre[i]+(1 if s[i]=='1' else 0)

        st=[]
        en=[] 
        i=0
        while i<n:
            if s[i]=='0':
                j=i
                while j+1<n and s[j+1]=='0':
                    j+=1
                st.append(i)
                en.append(j)
                i=j+1
            else:
                i+=1
        ln=[en[k]- st[k]+1 for k in range(len(st))]
        pairs=[ln[k]+ln[k+1] for k in range(len(ln)-1)]

        tb=[pairs]
        step=1
        while 2*step <= len(pairs):
            prev=tb[-1]
            tb.append([max(prev[k], prev[k+step]) for k in range(len(prev)-step)])
            step*=2
        res=[]
        for l,r in queries:
            ones= pre[n]
            a= bisect_left(en,l)
            b=bisect_right(st,r) -1
            if b-a<1:
                res.append(ones)
                continue
            first=min(en[a],r) - max(st[a],l)+1
            last= min(en[b],r) - max(st[b],l)+1 
            if b-a== 1:
                gain= first+last
            else:    
                gain=max(first+ln[a+1], ln[b-1]+last)
                if a+1<=b-2:
                    x=a+1
                    y=b-2
                    k=(y-x+1).bit_length()-1
                    gain=max(gain,tb[k][x], tb[k][y-(1<<k)+1])
            res.append(ones+gain)
        return res            
