class Solution:
    def makeGood(self, s: str) -> str:
        index = set()
        for c in s:
            index.add(c)

        for c in s:
            if c.lower() in index and c.upper() in index:
                index.remove(c.lower())
                index.remove(c.upper())
        return "".join(index)
