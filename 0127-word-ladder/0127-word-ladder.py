class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        q = [(beginWord,1)]
        vis = set(wordList)
        #print(vis)
        if beginWord in vis:
            vis.remove(beginWord)
        l = list(string.ascii_lowercase)
        while q:
            word, steps = q.pop(0)

            if word == endWord:
                return steps

            for i in range(len(word)):
                for ch in l:
                    s = word[:i] + ch + word[i + 1:]
                    #print(s)
                    if s in vis:
                        #print(s)
                        q.append((s, steps+1))
                        vis.remove(s)
        return 0
