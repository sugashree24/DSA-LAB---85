class Node:
    def __init__(self, data, power):
        self.data = data
        self.power = power
        self.next = None

    # Update node value
    def updateRecord(self, data, power):
        self.data = data
        self.power = power


class AddPolynomial:
    def __init__(self):
        self.head = None

    # Display polynomial
    def display(self):
        if self.head is None:
            print("Empty Polynomial")
            return

        temp = self.head

        while temp is not None:
            if temp != self.head:
                print("+", end=" ")

            print(temp.data, end="")

            if temp.power != 0:
                print("x^", temp.power, end=" ", sep="")
            else:
                print(" ", end="")

            temp = temp.next

        print()

    # Add node with given coefficient and power
    def addNode(self, data, power):
        if self.head is None:
            self.head = Node(data, power)

        else:
            temp = self.head
            location = None

            while temp is not None and temp.power >= power:
                location = temp
                temp = temp.next

            # If same power exists
            if location is not None and location.power == power:
                location.data = location.data + data

            else:
                node = Node(data, power)

                # Insert at beginning
                if location is None:
                    node.next = self.head
                    self.head = node

                # Insert at middle or end
                else:
                    node.next = location.next
                    location.next = node

    # Add two polynomials
    def addTwoPolynomials(self, other):
        result = None
        tail = None

        first = self.head
        second = other.head

        while first is not None or second is not None:

            node = Node(0, 0)

            if first is not None and second is not None:

                if first.power == second.power:
                    node.updateRecord(
                        first.data + second.data,
                        first.power
                    )
                    first = first.next
                    second = second.next

                elif first.power > second.power:
                    node.updateRecord(first.data, first.power)
                    first = first.next

                else:
                    node.updateRecord(second.data, second.power)
                    second = second.next

            elif first is not None:
                node.updateRecord(first.data, first.power)
                first = first.next

            else:
                node.updateRecord(second.data, second.power)
                second = second.next

            if result is None:
                result = node
                tail = node
            else:
                tail.next = node
                tail = node

        return result


def main():

    poly1 = AddPolynomial()
    poly2 = AddPolynomial()
    result = AddPolynomial()

    # Polynomial A
    poly1.addNode(9, 3)
    poly1.addNode(4, 2)
    poly1.addNode(3, 0)
    poly1.addNode(7, 1)
    poly1.addNode(3, 4)

    # Polynomial B
    poly2.addNode(7, 3)
    poly2.addNode(4, 0)
    poly2.addNode(6, 1)
    poly2.addNode(1, 2)

    print("\nPolynomial A:")
    poly1.display()

    print("Polynomial B:")
    poly2.display()

    result.head = poly1.addTwoPolynomials(poly2)

    print("Result:")
    result.display()


if __name__ == "__main__":
    main()
