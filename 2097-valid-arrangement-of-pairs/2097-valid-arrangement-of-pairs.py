class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        g={}
        out={}
        inn={}

        for s,e in pairs:
            if s not in g:
                g[s]=[]
            g[s].append(e)
            out[s]=out.get(s,0)+1
            inn[e]=inn.get(e,0)+1

        start=pairs[0][0]
        for node in out:
            if out[node]- inn.get(node,0) ==1:
                start=node
                break
        st=[start]
        path=[]

        while st:
            cur=st[-1]
            if cur in g and g[cur]:
                st.append(g[cur].pop())
            else:
                path.append(st.pop())
        path.reverse()

        res=[]
        for i in range(len(path)-1):
            res.append([path[i],path[i+1]])

        return res    
