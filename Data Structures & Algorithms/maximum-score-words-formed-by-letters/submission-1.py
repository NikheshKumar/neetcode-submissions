class Solution:
    def maxScoreWords(self, words: List[str], letters: List[str], score: List[int]) -> int:


        letter_freq = Counter(letters)

        def possible_word_formation(w, freq):
            count = Counter(w)
            for c in count:
                if count[c] > freq[c]:
                    return False
            return True


        def get_score(w):
            tot = 0 
            for char in w:
                tot += score[ord(char)-ord("a")]
            return tot

        def bt(i):
            if i==len(words):
                return 0

            res = bt(i+1)

            if possible_word_formation(words[i], letter_freq):
                for char in words[i]:
                    letter_freq[char] -= 1
                res = max(res, get_score(words[i]) + bt(i+1))
                for char in words[i]:
                    letter_freq[char] += 1

            return res


        return bt(0)


        
