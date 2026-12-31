class PrefixNode:
    def __init__(self, val = ""):
        self.next = [None] * 26
        self.val = val
        self.end = False
    
class PrefixTree:

    def __init__(self):
        self.head = PrefixNode()

    def insert(self, word: str) -> None:
        node = self.head
        for w in word:
            idx = ord(w) - ord("a")
            if node.next[idx] == None:
                node.next[idx] = PrefixNode(w)
            node = node.next[idx]
        node.end = True

    def search(self, word: str) -> bool:
        node = self.head
        for w in word:
            idx = ord(w) - ord("a")
            if node.next[idx] == None:
                return False
            node = node.next[idx]
        return node.end

    def startsWith(self, prefix: str) -> bool:
        node = self.head
        for w in prefix:
            idx = ord(w) - ord("a")
            if node.next[idx] == None:
                return False
            node = node.next[idx]
        return True
        
        
        