import heapq

class ListNode:
    def __init__(self, val=0):
        self.val = val
        self.next = None

def mergeKLists(lists):
    arr = []
    for head in lists:
        while head:
            heapq.heappush(arr, head.val)
            head = head.next

    dummy = ListNode()
    temp = dummy

    while arr:
        temp.next = ListNode(heapq.heappop(arr))
        temp = temp.next

    return dummy.next

a = ListNode(1)
a.next = ListNode(4)
a.next.next = ListNode(5)

b = ListNode(1)
b.next = ListNode(3)
b.next.next = ListNode(4)

c = ListNode(2)
c.next = ListNode(6)

result = mergeKLists([a, b, c])

while result:
    print(result.val, end=" ")
    result = result.next
