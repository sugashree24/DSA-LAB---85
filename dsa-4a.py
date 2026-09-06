# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Linked List class
class LL:
    def __init__(self):
        self.head = None

    # Display the linked list
    def display(self):
        if self.head is None:
            print("List is Empty")
            return

        temp = self.head
        while temp:
            print(temp.data, "--->", end=" ")
            temp = temp.next
        print("None")

    # Insert node at the beginning
    def insert_beginning(self, data):
        nb = Node(data)
        nb.next = self.head
        self.head = nb

    # Insert node at the end
    def insert_end(self, data):
        ne = Node(data)

        if self.head is None:
            self.head = ne
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = ne

    # Insert node at a specific position
    def insert_position(self, pos, data):
        np = Node(data)
        temp = self.head

        for i in range(pos - 1):
            temp = temp.next

        np.next = temp.next
        temp.next = np

    # Delete node at the beginning
    def delete_beginning(self):
        if self.head is None:
            print("List is Empty")
            return

        temp = self.head
        self.head = temp.next
        temp.next = None

    # Delete node at the end
    def delete_end(self):
        if self.head is None:
            print("List is Empty")
            return

        if self.head.next is None:
            self.head = None
            return

        prev = self.head
        temp = self.head.next

        while temp.next is not None:
            temp = temp.next
            prev = prev.next

        prev.next = None

    # Delete node at a specific position
    def delete_position(self, pos):
        if self.head is None:
            print("List is Empty")
            return

        if pos == 0:
            self.delete_beginning()
            return

        prev = self.head
        temp = self.head.next

        for i in range(pos - 1):
            temp = temp.next
            prev = prev.next

        prev.next = temp.next


# Create object for Linked List
obj = LL()

# Create node 1 with data 10
n1 = Node(10)
obj.head = n1

# Create node 2 with data 20
n2 = Node(20)
n1.next = n2

# Create node 3 with data 30
n3 = Node(30)
n2.next = n3


# Display the created linked list
print("DISPLAY THE CREATED LIST .....")
obj.display()

# Insert 5 at the beginning
obj.insert_beginning(5)
print("\nAFTER INSERTING 5 AT THE BEGINNING....")
obj.display()

# Insert 40 at the end
obj.insert_end(40)
print("\nINSERTING 40 AT THE END OF THE LIST")
obj.display()

# Insert 25 at the 3rd position
obj.insert_position(3, 25)
print("\nINSERTING 25 AT THE MIDDLE OF THE LIST")
obj.display()

# Delete the first node
obj.delete_beginning()
print("\nAFTER DELETING THE FIRST NODE 5 FROM THE LIST...")
obj.display()

# Delete the last node
obj.delete_end()
print("\nAFTER DELETING THE LAST NODE 40 FROM THE LIST...")
obj.display()

# Delete node at position 1
obj.delete_position(1)
print("\nAFTER DELETING MIDDLE NODE 25 FROM THE LIST...")
obj.display()
