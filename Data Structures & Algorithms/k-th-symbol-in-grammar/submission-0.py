class Solution:
    def kthGrammar(self, n: int, k: int) -> int:

        if n==1:
            return 0

        parent = self.kthGrammar(n-1, (k+1)//2)

        return parent ^ 1 if k % 2 == 0 else parent
        
