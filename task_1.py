class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def merge_sort(self, head):
        if head is None or head.next is None:
            return head
        mid = self.get_middle(head)
        next_to_mid = mid.next
        mid.next = None
        left = self.merge_sort(head)
        right = self.merge_sort(next_to_mid)
        return self.sorted_merge(left, right)

    def get_middle(self, head):
        slow, fast = head, head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    def sorted_merge(self, a, b):
        if a is None:
            return b
        if b is None:
            return a
        if a.data <= b.data:
            result = a
            result.next = self.sorted_merge(a.next, b)
        else:
            result = b
            result.next = self.sorted_merge(a, b.next)
        return result

    def sort(self):
        self.head = self.merge_sort(self.head)

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def from_list(self, values):
        self.head = None
        for value in reversed(values):
            new_node = Node(value)
            new_node.next = self.head
            self.head = new_node


# =======================
#        ТЕСТИ
# =======================
if __name__ == "__main__":
    # Тест 1: реверсування
    ll = LinkedList()
    ll.from_list([1, 2, 3, 4, 5])
    ll.reverse()
    assert ll.to_list() == [5, 4, 3, 2, 1]

    # Тест 2: сортування
    ll.from_list([5, 1, 4, 2, 3])
    ll.sort()
    assert ll.to_list() == [1, 2, 3, 4, 5]

    # Тест 3: злиття
    a = LinkedList()
    a.from_list([1, 3, 5])
    b = LinkedList()
    b.from_list([2, 4, 6])
    merged = LinkedList()
    merged.head = merged.sorted_merge(a.head, b.head)
    assert merged.to_list() == [1, 2, 3, 4, 5, 6]

    print("✅ Усі тести пройдені успішно!")
