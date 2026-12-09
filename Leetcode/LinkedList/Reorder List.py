# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        stack=[]
        curr=head
        while curr:
            stack.append(curr.val)
            curr=curr.next
        dummy=ListNode(-1)
        res=[]
        left=0
        right=len(stack)-1
        while left<=right:
            res.append(stack[left])
            if left!=right:
                res.append(stack[right])
            left+=1
            right-=1
        curr=head
        for i in res:
            curr.val=i
            curr=curr.next
        return head
        