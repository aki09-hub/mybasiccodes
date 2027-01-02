# class Solution():
#     def removeNthFromEnd(self, head, n):
#         self.head = head
#         head.pop(-n)
#         return head

# head=[1,2,3,4,5]
# c1=Solution()
# print(c1.removeNthFromEnd(head, 2))

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    fast = slow = dummy

    # Move fast n+1 steps ahead
    for _ in range(n + 1):
        fast = fast.next

    while fast:
        fast = fast.next
        slow = slow.next

    # Remove the target node
    slow.next = slow.next.next

    return dummy.next