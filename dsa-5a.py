class StackUsingArray:
    def __init__(self):
        self.stack = []

    # Push element into stack
    def push(self, element):
        self.stack.append(element)

    # Pop element from stack
    def pop(self):
        if not self.isEmpty():
            lastElement = self.stack[-1]
            del self.stack[-1]
            return lastElement
        else:
            return "Stack Already Empty"

    # Check whether stack is empty
    def isEmpty(self):
        return self.stack == []

    # Print stack
    def printStack(self):
        print(self.stack)


# Main code
if __name__ == "__main__":
    s = StackUsingArray()

    print("***** Stack Using Array *****")

    while True:
        el = int(input(
            "\n1 for Push\n"
            "2 for Pop\n"
            "3 to check if it is Empty\n"
            "4 to print Stack\n"
            "5 to exit\n"
            "Enter your choice: "
        ))

        if el == 1:
            item = input("Enter Element to push in stack: ")
            s.push(item)

        elif el == 2:
            print(s.pop())

        elif el == 3:
            print(s.isEmpty())

        elif el == 4:
            s.printStack()

        elif el == 5:
            break

        else:
            print("Invalid Choice")
