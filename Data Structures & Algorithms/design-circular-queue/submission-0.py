class MyCircularQueue:

    def __init__(self, k: int):
        self.q = []
        self.k = k 
        

    def enQueue(self, value: int) -> bool:
        if len(self.q) == self.k:
            return False
        else:
            self.q.append(value)
            return True
        

    def deQueue(self) -> bool:
        if not self.q:
            return False
        else:
            self.q.pop(0)
            return True
        

    def Front(self) -> int:
        if self.q:
            return self.q[0]
        else:
            return -1
        

    def Rear(self) -> int:
        if self.q:
            return self.q[-1]
        else:
            return -1
        

    def isEmpty(self) -> bool:
        if not self.q:
            return True
        else:
            return False
        

    def isFull(self) -> bool:
        if len(self.q)==self.k:
            return True
        else:
            return False
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()