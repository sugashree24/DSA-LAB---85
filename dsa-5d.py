class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.head = None

    # Display queue
    def display(self):
        temp = self.head
        print("Queue is: [", end="")

        while temp:
            print(temp.data, end=", ")
            temp = temp.next

        print("]")

    # Add element to queue
    def enqueue(self, data):
        if self.head is None:
            self.head = Node(data)
        else:
            temp = self.head

            while temp.next is not None:
                temp = temp.next

            temp.next = Node(data)

        self.display()

    # Remove element from queue
    def dequeue(self):
        if self.head is None:
            print("Queue is Empty")
            self.display()
            return None
        else:
            data = self.head.data
            self.head = self.head.next
            self.display()
            return data


def main():
    Q = Queue()

    while True:
        print("\n1. Enqueue")
        print("2. Dequeue")
        print("3. Exit")

        choice = input("Enter your option: ")

        if choice == '1':
            d = int(input("Enter data: "))
            Q.enqueue(d)

        elif choice == '2':
            print("Deleted element is:", Q.dequeue())

        elif choice == '3':
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    main()
