class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, node):
        # Your code
        node.prev.next=node.next
        node.next.prev=node.prev

    def insert(self, node):
        # Your code
        last=self.tail.prev
        node.next=self.tail
        node.prev=last
        last.next=node
        self.tail.prev=node

    def get(self, key: int) -> int:
        # Your code
        if key not in self.cache:
            return -1
        node=self.cache[key]
        self.remove(node)
        self.insert(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        # Your code
        if key in self.cache:
            node=self.cache[key]
            node.value=value
            self.remove(node)
            self.insert(node)
            return None
        if len(self.cache)>=self.capacity:
            lru=self.head.next
            self.remove(lru)
            del self.cache[lru.key]
        node=Node(key,value)
        self.cache[key]=node
        self.insert(node)
        return None
        
        
        




