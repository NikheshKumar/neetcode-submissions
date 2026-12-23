class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:

        l=0
        r=0

        while l<len(word) and r<len(abbr):
            if abbr[r]=='0':
                return False

            if word[l]==abbr[r]:
                l+=1
                r+=1
                continue

            if abbr[r].isalpha() and word[l]!=abbr[r]:
                return False 

            else:
                n = []
                while r<len(abbr) and abbr[r].isdigit():
                    n.append(abbr[r])
                    r+=1

                m = int("".join(n))
                
                l += m

        return l==len(word) and r==len(abbr)




        