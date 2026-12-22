# Reverse a doubly linked list (https://www.hackerrank.com/challenges/reverse-a-doubly-linked-list/problem)

def reverse(llist):
    curr = llist
    new_head = None

    while curr:
        curr.prev, curr.next = curr.next, curr.prev
        new_head = curr
        curr = curr.prev

    return new_head
