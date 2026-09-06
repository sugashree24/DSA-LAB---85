class Node:
    def __init__(self, val):
        self.value = val
        self.next = None


class CSLL:
    def __init__(self):
        self.head = None

    # Add a node
    def add(self, val):
        if self.empty() is True:
            self.head = Node(val)
            self.head.next = self.head
            print("Head value created")
            return

        opt = int(input(
            "Enter 1 to add a Node at the beginning\n"
            "Enter 2 to add a Node at the end\n"
            "Enter 3 to add a Node in the middle :: "
        ))

        # Insert at beginning
        if opt == 1:
            a = Node(val)
            a.next = self.head

            n = self.head
            while n.next is not self.head:
                n = n.next

            n.next = a
            self.head = a

        # Insert at end
        elif opt == 2:
            i = self.head

            while i.next is not self.head:
                i = i.next

            i.next = Node(val)
            i.next.next = self.head

        # Insert at specific position
        elif opt == 3:
            pos = int(input("Enter the position :: "))

            i = 1
            n = self.head
            f = n.next
            flag = 0

            while f is not self.head:
                if i == pos:
                    flag = 1
                    break

                f = f.next
                n = n.next
                i = i + 1

            if flag == 1:
                n.next = Node(val)
                n.next.next = f
            else:
                print("Position not found")

        else:
            print("Wrong option")

    # Delete a node
    def delete(self):
        if self.empty() is True:
            print("Linked List empty")
            return

        # If only one node is present
        elif self.head.next is self.head:
            self.head = None
            print("Node deleted")
            return

        opt = int(input(
            "Enter 1 to delete the beginning element\n"
            "Enter 2 to delete the last element\n"
            "Enter 3 to delete elements in between :: "
        ))

        # Delete beginning
        if opt == 1:
            n = self.head

            while n.next is not self.head:
                n = n.next

            n.next = self.head.next
            self.head = self.head.next

        # Delete end
        elif opt == 2:
            n = self.head

            while n.next.next is not self.head:
                n = n.next

            n.next = self.head

        # Delete middle node
        elif opt == 3:
            op = int(input(
                "Enter 1 to delete by position\n"
                "Enter 2 to delete by value :: "
            ))

            # Delete by position
            if op == 1:
                pos = int(input("Enter the position :: "))

                i = 1
                n = self.head
                f = self.head.next
                flag = 0

                while f is not self.head:
                    if i == pos:
                        flag = 1
                        break

                    i = i + 1
                    n = n.next
                    f = f.next

                if flag == 1:
                    n.next = f.next
                else:
                    print("Position not found")

            # Delete by value
            elif op == 2:
                val = int(input("Enter the value you want to delete :: "))

                n = self.head
                f = self.head.next
                flag = 0

                while f is not self.head:
                    if f.value == val:
                        flag = 1
                        break

                    f = f.next
                    n = n.next

                if flag == 1:
                    n.next = f.next
                else:
                    print("Value not found")

            else:
                print("Wrong option")

        else:
            print("Wrong option")

    # Clear linked list
    def clear(self):
        self.head = None
        print("Linked List cleared")

    # Check whether list is empty
    def empty(self):
        if self.head is None:
            return True
        else:
            return False

    # Display linked list
    def display(self):
        if self.empty() is True:
            print("Linked List empty")
            return

        print("\nTHE LINKED LIST")
        print(self.head.value, "<== HEAD")

        n = self.head.next

        while n is not self.head:
            print(n.value)
            n = n.next

        print("Linked List ends")


# Create Circular Singly Linked List object
obj = CSLL()


# Main menu
while True:
    option = int(input(
        "\nEnter 1 to add an element\n"
        "Enter 2 to delete an element\n"
        "Enter 3 to clear the Linked List\n"
        "Enter 4 to display the Linked List\n"
        "Enter 5 to exit\n"
        "Enter 6 to check whether list is empty :: "
    ))

    if option == 1:
        value = int(input("Enter the value you want to add :: "))
        obj.add(value)

    elif option == 2:
        obj.delete()

    elif option == 3:
        obj.clear()

    elif option == 4:
        obj.display()

    elif option == 5:
        print("Goodbye")
        break

    elif option == 6:
        print("Is Linked List Empty:", obj.empty())

    else:
        print("Wrong option")
