class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class MyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def is_empty(self):
        return self.head is None

    def insert_at_beginning(self, data):

        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def insert_at_end(self, data):

        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self.size += 1

    def insert_after(self, prev_node_data, data):

        current = self.head
        while current and current.data != prev_node_data:
            current = current.next
        if current is None:
            raise ValueError(f"Nodo con dato {prev_node_data} no encontrado.")
        new_node = Node(data)
        new_node.next = current.next
        current.next = new_node
        self.size += 1

    def delete_from_beginning(self):

        if self.head is None:
            raise ValueError("La lista está vacía.")
        removed = self.head
        self.head = self.head.next
        self.size -= 1
        return removed.data

    def delete_from_end(self):

        if self.head is None:
            raise ValueError("La lista está vacía.")
        current = self.head
        prev = None
        while current.next:
            prev = current
            current = current.next
        # current es el último
        if prev is None:
            # solo había un nodo
            data = current.data
            self.head = None
        else:
            data = current.data
            prev.next = None
        self.size -= 1
        return data

    def find(self, data):

        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False

    def to_list(self):

        arr = []
        current = self.head
        while current:
            arr.append(current.data)
            current = current.next
        return arr

    def __len__(self):
        return self.size

    def __str__(self):
        return " -> ".join(str(x) for x in self.to_list()) + " -> None"
