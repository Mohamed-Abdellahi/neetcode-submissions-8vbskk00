class Node:
    def __init__(self, val):
        self.val= val
        self.next= None


class LinkedList:
    
    def __init__(self):
        self.head= None
        self.tail= None
        self.size= 0

    def get(self, index: int) -> int:
        if index >= self.size or index < 0:
            return -1
        
        cur= self.head
        i=0
        while i < index:
            cur= cur.next
            i+=1
        return cur.val
        

    def insertHead(self, val: int) -> None:
        new_node = Node(val)
        new_node.next = self.head
        self.head = new_node

        if self.size == 0:  # first element in the list
            self.tail = new_node

        self.size += 1

    def insertTail(self, val: int) -> None:
        new_node = Node(val)

        if self.head is None or self.tail is None:  # la liste est vide
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1

    def remove(self, index: int) -> bool:
        if index < 0 or index >= self.size:
            return False

        if index == 0:
            self.head = self.head.next
            if self.size == 1:
                self.tail = None
            self.size -= 1
            return True

        cur = self.head
        i = 0
        while i < index - 1:
            cur = cur.next
            i += 1

        # cur is now the node before the one to remove
        cur.next = cur.next.next

        # if we removed the tail, update self.tail
        if index == self.size - 1:
            self.tail = cur

        self.size -= 1
        return True



    def getValues(self) -> List[int]:
        results= []
        cur= self.head
        while cur is not None:
            results.append(cur.val)
            cur= cur.next
        return results