# Cycle Detection (https://www.hackerrank.com/challenges/detect-whether-a-linked-list-contains-a-cycle/problem)

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return 1
    return 0
