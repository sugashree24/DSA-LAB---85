class Node:
    # Constructor to create a node
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    # Constructor
    def __init__(self):
        self.head = None

    # Check if stack is empty
    def isempty(self):
        return self.head is None

    # Push element into stack
    def push(self, data):
        newnode = Node(data)
        newnode.next = self.head
        self.head = newnode

    # Pop element from stack
    def pop(self):
        if self.isempty():
            return None
        else:
            poppednode = self.head
            self.head = self.head.next
            return poppednode.data

    # Return top element
    def top(self):
        if self.isempty():
            return None
        else:
            return self.head.data

    # Display stack
    def display(self):
        if self.isempty():
            print("Stack Underflow")
        else:
            iternode = self.head
            while iternode is not None:
                print(iternode.data, "->", end=" ")
                iternode = iternode.next
            print("None")


# Driver code
MyStack = Stack()

MyStack.push(10)
MyStack.push(20)
MyStack.push(30)
MyStack.push(40)

# Display stack elements
MyStack.display()

# Print top element
print("Top element is", MyStack.top())

# Delete top elements
MyStack.pop()
MyStack.pop()

# Display stack elements
MyStack.display()

# Print top element
print("Top element is", MyStack.top())
