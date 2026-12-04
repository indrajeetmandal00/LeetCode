# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def nodesBetweenCriticalPoints(self, head: ListNode | None) -> list[int]:
        previous= head
        current= head.next
        index=1
        firstCritical=-1
        lastCritical=-1
        minDistance=float('inf')

        while current.next:
            nextNode=current.next
            isCritical = (current.val>previous.val and current.val>nextNode.val) or (current.val < previous.val and current.val <nextNode.val)
            if isCritical:
                if firstCritical== -1:
                    firstCritical= index
                else:
                    minDistance=min(minDistance, index- lastCritical)
                lastCritical= index
            previous= current
            current= nextNode
            index+=1

        if firstCritical== lastCritical:
            return [-1,-1]
        return [minDistance, lastCritical - firstCritical]                    