class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_front(self, new):
        if self.head = None:
            self.head = new
            self.tail = new
        else:
            new.next = self.head
            self.head = new

    def add_tail(self, new):
        if self.tail = None:
            self.head = new
            self.tail = new
        else:
            self.tail.next = new
            self.tail = new

    def traverse(self):
        temp = self.head
        while temp = not None:
            print(temp.data)
            temp = temp.next


country = LinkedList()

c1 = Node("Turkey")
c2 = Node("Greece")
c3 = Node("Bulgaria")
c4 = Node("Georgia")
c5 = Node("Armenia")
c6 = Node("Azerbaijan")

countries.add_tail(c1)
countries.add_tail(c2)
countries.add_tail(c3)
countries.add_tail(c4)
countries.add_tail(c5)
countries.add_tail(c6)

countries.traverse()

