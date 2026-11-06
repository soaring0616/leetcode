# 2. Add Two Numbers (Medium)
# https://leetcode.com/problems/add-two-numbers/
# Tags: Linked List, Math, Recursion
# Approach: Traverse both linked lists simultaneously, adding corresponding node values and the carry.
#           Use a dummy node to simplify the creation of the result list.
#           In each iteration, calculate the sum (val1 + val2 + carry)
#           Create a new node with the digit value (total % 10) and update the carry (total //10)
# Complexity: O(max(m, n)) time, where m and n are lengths of the two linked lists.
#             O(max(m, n)) space, used to store the newly created result linked list.
# Run: python3.10 0070-climbing-stairs/solution.py
# -----------------------------------


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
# -----------------------------------

class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """

        dummy = ListNode(0)
        current = dummy
        carry = 0

        while l1 or l2 or carry:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            total = val1 + val2 + carry
            carry, remain = divmod(total, 10)
            current.next = ListNode(remain)
            current = current.next

            if l1: l1 = l1.next
            if l2: l2 = l2.next

        return dummy.next

def list_to_linked_list(lst):
    dummy = ListNode(0)
    current = dummy
    for val in lst:
        current.next = ListNode(val)
        current = current.next
    return dummy.next

def linked_list_to_list(node):
    result = []
    while node:
        result.append(node.val)
        node = node.next
    return result

if __name__ == '__main__':
    solution = Solution()

    cases = [
        ([2, 4, 3], [5, 6, 4], [7, 0, 8]),
        ([0], [0], [0]),
        ([9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9], [8, 9, 9, 9, 0, 0, 0, 1]),
        ([1], [2], [3]),
        ([5], [5], [0, 1]),
        ([1, 8], [0], [1, 8]),
        ([0], [1, 8], [1, 8]),
        ([9, 9], [1], [0, 0, 1]),
        ([1], [9, 9], [0, 0, 1]),
        ([2, 4, 3], [5, 6, 4], [7, 0, 8]),
        (
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [5, 6, 4],
            [6, 6, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        ),
        (
            [5, 6, 4],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [6, 6, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        ),
        ([9], [9], [8, 1]),
        ([9, 9], [9, 9], [8, 9, 1]),
        ([1, 2, 3], [4, 5, 6], [5, 7, 9]),
        ([7, 8, 9], [1, 2, 3], [8, 0, 3, 1]),
        ([1, 2, 3, 4, 5], [6, 7, 8], [7, 9, 1, 5, 5])
    ]
    for l1_test, l2_test, expected in cases:
        l1 = list_to_linked_list(l1_test)
        l2 = list_to_linked_list(l2_test)

        result_node = solution.addTwoNumbers(l1, l2)
        got = linked_list_to_list(result_node)

        assert got == expected, f"addTwoNumbers({l1_lst}, {l2_lst}): got {got}, expected {expected}"

    print("all tests passed")
