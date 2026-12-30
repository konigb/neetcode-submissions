class Node:
    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.size = 0
        self.cap = capacity
        self.head = None
        self.tail = None
        self.hashmap = {}

    def add_node(self, n: Node):
        if self.size == self.cap:
            self.del_node()
        
        if self.size == 0:
            self.tail = n
            self.head = n
        else:
            n.next = self.head
            self.head.prev = n
            self.head = n
        self.size += 1
        self.hashmap[n.key] = n
        
    def del_node(self):
        obj = Node(0,0)
        if self.size == 1:
            obj = self.tail
            self.tail = None
            self.head = None
        else:
            obj = self.tail
            tmp = self.tail.prev
            self.tail.prev = None
            tmp.next = None
            self.tail = tmp
        self.size -= 1
        print(obj.key)
        self.hashmap.pop(obj.key)

    def move_node(self, n: Node):
        if n == self.head:
            return
        prev_n = n.prev
        next_n = n.next
        if prev_n:
            prev_n.next = next_n
        if next_n:
            next_n.prev = prev_n
        if n == self.tail:
            self.tail = prev_n
        n.next = self.head
        self.head.prev = n
        self.head = n
        
    def get(self, key: int) -> int:
        # if not exists ignore
        if self.hashmap.get(key, None) == None:
            return -1
        n = self.hashmap[key]
        # move to the top
        self.move_node(n)
        return n.value

    def put(self, key: int, value: int) -> None:
        # if not exists add it 
        if self.hashmap.get(key, None) == None:
            n = Node(key, value)
            self.add_node(n)
        else:
            n = self.hashmap[key]
            n.value = value
            self.hashmap[key] = n
            self.move_node(n)
