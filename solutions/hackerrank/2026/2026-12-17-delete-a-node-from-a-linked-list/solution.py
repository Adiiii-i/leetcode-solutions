# Delete a Node (https://www.hackerrank.com/challenges/delete-a-node-from-a-linked-list/problem)

def deleteNode(llist, position):
    if llist is None:
        return None
    if position == 0:
        return llist.next

    curr = llist
    for _ in range(position - 1):
        if curr.next is None:
            return llist
        curr = curr.next

    if curr.next is not None:
        curr.next = curr.next.next

    return llist
