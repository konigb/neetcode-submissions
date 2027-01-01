class Trie():
    def __init__(self):
        self.next = [None] * 26
        self.end = False
    
class Solution:
    def insert(self, word: str, root: Optional[Trie]):
        node = root
        for w in word:
            idx = ord(w) - ord("a")
            if node.next[idx] == None:
                node.next[idx] = Trie()
            node = node.next[idx]
        node.end = True

    def createTrie(self, words: list[str], root: Optional[Trie]):
        for word in words:
            self.insert(word, root)
    
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # create the trie structure
        root = Trie()
        self.createTrie(words, root)
        res = set()
        rows, cols = len(board), len(board[0])
        def dfs(r, c, visited, node, word):
            if node.end:
                res.add(word)
            # invalid check
            if (r < 0 or c < 0 or r >= rows or c >= cols) or (r,c) in visited:
                return
            
            idx = ord(board[r][c]) - ord("a")
            if node.next[idx] == None:
                return          

            # mark as visited
            visited.add((r,c))
            word += board[r][c]

            found = (dfs(r-1, c, visited, node.next[idx], word) or
                     dfs(r+1, c, visited, node.next[idx], word) or
                     dfs(r, c-1, visited, node.next[idx], word) or
                     dfs(r, c+1, visited, node.next[idx], word))
            
            # backtrack
            visited.remove((r,c))
            # word = word[:-1]

        for r in range(rows):
            for c in range(cols):
                s = ""
                idx = ord(board[r][c]) - ord("a")
                if root.next[idx] != None:
                    dfs(r, c, set(), root, s)
        return list(res)

        