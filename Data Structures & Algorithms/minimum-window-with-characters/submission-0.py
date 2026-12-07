class Solution:
    def minWindow(self, s: str, t: str) -> str:

        l=0
        t_count = Counter(t)
        window_count = {}
        res = [0,0]
        k = float("inf")
        have = 0
        need = len(t_count)
        

        for r in range(len(s)):
            window_count[s[r]] = window_count.get(s[r], 0) + 1

            if s[r] in t_count and window_count[s[r]]==t_count[s[r]]:
                have += 1

            while have==need:
                if r-l+1 < k:
                    res = [l,r]
                    k = r-l+1
            
                window_count[s[l]] -= 1

                if s[l] in t_count and window_count[s[l]] < t_count[s[l]]:
                    have -= 1
                
                l += 1
                    


        return s[res[0]:res[1]+1] if k != float("inf") else ""

        