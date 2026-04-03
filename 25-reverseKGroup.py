# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def reverseKGroup(self, head, k):
        """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]
        """
        # Check if there are at least k nodes remaining from `head`
        node = head
        for _ in range(k):
            if not node:
                return head
            node = node.next

        # Reverse the first k nodes
        prev = None
        curr = head
        for _ in range(k):
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        # `prev` is now the new head of this reversed group.
        # `head` is now the tail of this group, connect it to the recursively
        # reversed remainder (curr points to the node right after this group).
        head.next = self.reverseKGroup(curr, k)

        return prev