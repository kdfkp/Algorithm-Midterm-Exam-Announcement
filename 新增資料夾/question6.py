class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None

head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(4)

curr = head
while curr:
    print(curr.val, end=" ")
    curr = curr.next
print()