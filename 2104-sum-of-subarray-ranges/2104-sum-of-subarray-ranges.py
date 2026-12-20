class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        def f(a):
            n=len(a); st=[]; res=0
            for i in range (n+1):
                while st and (i==n or a[st[-1]] <=a[i]):
                    j=st.pop()
                    l=st[-1] if st else -1
                    res+=a[j]*(j-l)*(i-j)
                st.append(i)
            return res
        return f(nums)+f([-x for x in nums])             
                                                                            