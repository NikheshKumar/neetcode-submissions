class Solution:
    def addOperators(self, num: str, target: int) -> List[str]:

        res = []

        def bt(i, path, val, last):

            if i==len(num):
                if val==target:
                    res.append(path)

                return 

            
            for j in range(i+1, len(num)+1):
                if j>i+1 and num[i]=="0":
                    break

                s = num[i:j]
                curr = int(s)

                if i==0:
                    bt(j, s, curr, curr)

                else:
                    bt(j, path + "+" + s, val + curr, curr)
                    bt(j, path + "-" + s, val - curr, -curr)
                    bt(j, path + "*" + s, val - last + last * curr, last * curr)
        

        bt(0, "", 0, 0)
        return res
