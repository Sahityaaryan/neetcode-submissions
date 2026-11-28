# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        if head == None or head.next==None or head.next.next == None:
            return
        
        curr = head
        arr: List[ListNode] = []

        while curr != None:
            arr.append(curr)
            curr = curr.next

# 1:45

        lead,lag = 0, len(arr)-1
        next = None
        is_lead = True

        while lead < lag:
            if is_lead == True:
                curr = arr[lead]
                lead += 1
                next = arr[lag]
            else:
                curr = arr[lag]
                lag -= 1
                next = arr[lead]

            curr.next = next
            is_lead = (not is_lead)

        curr= curr.next
        curr.next = None
        return


