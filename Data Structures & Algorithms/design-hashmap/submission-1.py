class MyHashMap:

    def __init__(self):
        self.hash={}

    def put(self, key: int, value: int) -> None:
        if key in self.hash:
            self.hash[key]=value
        self.hash[key]=value
        

    def get(self, key: int) -> int:
        if key in self.hash:
            return self.hash[key]
        return -1

    def remove(self, key: int) -> None:
        if key in self.hash:
            self.hash[key]=-1
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)