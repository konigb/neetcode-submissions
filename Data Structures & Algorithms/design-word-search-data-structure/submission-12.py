class Node:
    def __init__(self):
        self.next = [None] * 26
        self.end = False

class WordDictionary:

    def __init__(self):
        self.root = Node()

    def addWord(self, word: str) -> None:
        node = self.root
        for w in word:
            idx = ord(w) - ord("a")
            if node.next[idx] == None:
                node.next[idx] = Node()
            node = node.next[idx]
        node.end = True

    def search(self, word: str) -> bool:
        q = [(self.root, word)]
        while q:
            node, wrd = q[-1]
            q.pop()
            while wrd:
                w = wrd[0]
                if w == ".":
                    # add all the none empty words at this level
                    for i in range(0,26):
                        if node.next[i] == None:
                            continue
                        q.append((node.next[i], wrd[1:]))
                    # go down one of the path
                    if len(q) > 0:
                        node, wrd = q[-1]
                        q.pop()
                    else:
                        break
                else:
                    idx = ord(w) - ord("a")
                    if node.next[idx] == None:
                        break
                    node = node.next[idx]
                    wrd = wrd[1:]
            if len(wrd) == 0:
                # print(len(wrd), node.end)
                return node.end
        return False
            


                


        
