class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DLL:
    def __init__(self):
        self.head = None

    # Function to display the Doubly Linked List
    def display(self):
        if self.head is None:
            print("Empty Doubly Linked List")
        else:
            temp = self.head
            while temp:
                print(temp.data, "--->", end=" ")
                temp = temp.next
            print()

    # Insert at beginning
    def insert_beginning(self, data):
        n = Node(data)

        if self.head is not None:
            n.next = self.head
            self.head.prev = n

        self.head = n

    # Insert at end
    def insert_end(self, data):
        n = Node(data)

        if self.head is None:
            self.head = n
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        temp.next = n
        n.prev = temp

    # Insert at a particular position
    def insert_position(self, pos, data):
        n = Node(data)

        if self.head is None:
            self.head = n
            return

        if pos == 1:
            self.insert_beginning(data)
            return

        temp = self.head

        for i in range(1, pos - 1):
            if temp.next is None:
                print("Position not found")
                return
            temp = temp.next

        n.next = temp.next
        n.prev = temp

        if temp.next is not None:
            temp.next.prev = n

        temp.next = n

    # Delete at beginning
    def delete_beginning(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head
        self.head = temp.next

        if self.head is not None:
            self.head.prev = None

        temp.next = None

    # Delete at end
    def delete_end(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        if temp.next is None:
            self.head = None
            return

        while temp.next is not None:
            temp = temp.next

        temp.prev.next = None
        temp.prev = None

    # Delete at a particular position
    def delete_position(self, pos):
        if self.head is None:
            print("List is empty")
            return

        if pos == 1:
            self.delete_beginning()
            return

        temp = self.head

        for i in range(1, pos):
            if temp is None:
                print("Position not found")
                return
            temp = temp.next

        if temp is None:
            print("Position not found")
            return

        if temp.next is not None:
            temp.next.prev = temp.prev

        temp.prev.next = temp.next

        temp.next = None
        temp.prev = None


# Create object for DLL class
obj = DLL()

# Creating nodes
n1 = Node(10)
obj.head = n1

n2 = Node(20)
n2.prev = n1
n1.next = n2

n3 = Node(30)
n3.prev = n2
n2.next = n3

n4 = Node(40)
n4.prev = n3
n3.next = n4

print("Created doubly linked list...")
obj.display()

# Insert at beginning
obj.insert_beginning(5)
print("After inserting 5 at the beginning...")
obj.display()

# Insert at end
obj.insert_end(50)
print("After inserting 50 at the end...")
obj.display()

# Insert at position
obj.insert_position(4, 25)
print("After inserting 25 as 4th item...")
obj.display()

# Delete at beginning
obj.delete_beginning()
print("Deletion at the beginning...")
obj.display()

# Delete at end
obj.delete_end()
print("Deletion at the end...")
obj.display()

# Delete at position
obj.delete_position(3)
print("Deleting the 3rd item...")
obj.display()
