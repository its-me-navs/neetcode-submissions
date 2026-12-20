# Language - python
# Approach - array of size 1000 each containing a linked list (hash the key)
# Complexity - T: O(N/K), S: O(K+M) n-total keys, k-bucket size, m- unique keys
# Edge Case - collision
class LL_node:
    def __init__(self, key, value,next=None):
        self.key=key
        self.value=value
        self.next=next
class MyHashMap:

    def __init__(self):
        self.buckets=[LL_node(-1,-1) for _ in range(1000)]
        

    def put(self, key: int, value: int) -> None:
        k=key%1000
        cur=self.buckets[k]
        while cur.next:
            if cur.next.key==key:
                cur.next.value=value
                return
            cur=cur.next
        cur.next=LL_node(key,value)
        

    def get(self, key: int) -> int:
        k=key%1000
        cur=self.buckets[k]
        while cur.next:
            if cur.next.key==key:
                return cur.next.value
            cur=cur.next
        return -1

    def remove(self, key: int) -> None:
        k=key%1000
        cur=self.buckets[k]
        while cur.next:
            if cur.next.key==key:
                cur.next=cur.next.next
                return 
            cur=cur.next
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)