from collections import OrderedDict
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity=capacity
        self.cache=OrderedDict()
        

    def get(self, key: int) -> int:
        if not key in self.cache:
            return -1
        node=self.cache[key]
        self.cache.move_to_end(key)
        return self.cache[key]

        
        
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key]=value
            self.cache.move_to_end(key)
            return None
        if len(self.cache) >= self.capacity:
            self.cache.popitem(last=False)
            self.cache[key]=value
            return None
        self.cache[key]=value
        return None
