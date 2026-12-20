# Language - python
# Approach - array of size 1000, with ll attached to each, and hashing for key
# Complexity - T: O(N/K), S: O(K+M) N=total keys, K-bucket size, M-unique keys
# Edge Case - emptyl duplicate
class LL_node:
    def __init__(self,key, next=None):
        self.key=key
        self.next=next
class MyHashSet:

    def __init__(self):
        self.buckets=[LL_node(-1) for _ in range(1000)]

    def add(self, key: int) -> None:
        k=key%1000
        cur=self.buckets[k]
        while cur.next:
            if cur.next.key==key:
                return
            cur=cur.next
        cur.next=LL_node(key)

    def remove(self, key: int) -> None:
        k=key%1000
        cur=self.buckets[k]
        while cur.next:
            if cur.next.key==key:
                cur.next=cur.next.next
                return
            cur=cur.next

    def contains(self, key: int) -> bool:
        k=key%1000
        cur=self.buckets[k]
        while cur.next:
            if cur.next.key==key:
                return True
            cur=cur.next
        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)