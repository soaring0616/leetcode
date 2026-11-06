// 2. Add Two Numbers (Medium)
// https://leetcode.com/problems/add-two-numbers/
// Tags: Linked List, Math
// Approach: Traverse both linked lists simultaneously, adding corresponding node values and the carry.
//           Use a dummy node to simplify the creation of the result list.
//           In each iteration, calculate the sum (val1 + val2 + carry).
//           Create a new node with the digit value (total % 10) and update the carry (total / 10).
// Complexity: O(max(m, n)) time, where m and n are the lengths of the two linked lists.
//             O(max(m, n)) space, used to store the newly created result linked list.
// Run: g++ -std=c++11 solution.cpp -o solution && ./solution_cpp

#include <iostream>
#include <vector>
#include <cassert>

// Definition for singly-linked list.
struct ListNode {
    int val;
    ListNode *next;
    ListNode() : val(0), next(nullptr) {}
    ListNode(int x) : val(x), next(nullptr) {}
    ListNode(int x, ListNode *next) : val(x), next(next) {}
};

class Solution {
public:
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        ListNode dummy(0);
        ListNode* current = &dummy;
        int carry = 0;
        
        while (l1 != nullptr || l2 != nullptr || carry != 0) {
            int val1 = (l1 != nullptr) ? l1->val : 0;
            int val2 = (l2 != nullptr) ? l2->val : 0;
            
            int total = val1 + val2 + carry;
            carry = total / 10;
            
            current->next = new ListNode(total % 10);
            current = current->next;
            
            if (l1 != nullptr) l1 = l1->next;
            if (l2 != nullptr) l2 = l2->next;
        }
        
        return dummy.next;
    }
};

// ==========================================
// Helper functions for Test Cases
// ==========================================

ListNode* createList(const std::vector<int>& arr) {
    ListNode dummy(0);
    ListNode* current = &dummy;
    for (int val : arr) {
        current->next = new ListNode(val);
        current = current->next;
    }
    return dummy.next;
}

std::vector<int> listToVector(ListNode* head) {
    std::vector<int> result;
    while (head != nullptr) {
        result.push_back(head->val);
        head = head->next;
    }
    return result;
}

void freeList(ListNode* head) {
    while (head != nullptr) {
        ListNode* temp = head;
        head = head->next;
        delete temp;
    }
}

// ==========================================
// Test Runner
// ==========================================

struct TestCase {
    std::vector<int> l1;
    std::vector<int> l2;
    std::vector<int> expected;
};

int main() {
    Solution solution;
    
    std::vector<TestCase> cases = {
        {{2, 4, 3}, {5, 6, 4}, {7, 0, 8}},
        {{0}, {0}, {0}},
        {{9, 9, 9, 9, 9, 9, 9}, {9, 9, 9, 9}, {8, 9, 9, 9, 0, 0, 0, 1}},
        {{1}, {2}, {3}},
        {{5}, {5}, {0, 1}},
        {{1, 8}, {0}, {1, 8}},
        {{0}, {1, 8}, {1, 8}},
        {{9, 9}, {1}, {0, 0, 1}},
        {{1}, {9, 9}, {0, 0, 1}},
        {{2, 4, 3}, {5, 6, 4}, {7, 0, 8}},
        {
            {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
            {5, 6, 4},
            {6, 6, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        },
        {
            {5, 6, 4},
            {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1},
            {6, 6, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1}
        },
        {{9}, {9}, {8, 1}},
        {{9, 9}, {9, 9}, {8, 9, 1}},
        {{1, 2, 3}, {4, 5, 6}, {5, 7, 9}},
        {{7, 8, 9}, {1, 2, 3}, {8, 0, 3, 1}},
        {{1, 2, 3, 4, 5}, {6, 7, 8}, {7, 9, 1, 5, 5}}
    };
    
    for (size_t i = 0; i < cases.size(); ++i) {
        ListNode* l1 = createList(cases[i].l1);
        ListNode* l2 = createList(cases[i].l2);
        
        ListNode* result_node = solution.addTwoNumbers(l1, l2);
        std::vector<int> got = listToVector(result_node);
        
        if (got != cases[i].expected) {
            std::cerr << "Test " << i + 1 << " failed!\n";
            assert(got == cases[i].expected); 
        }
        
        // Clean up memory
        freeList(l1);
        freeList(l2);
        freeList(result_node);
    }

    std::cout << "all tests passed\n";
    return 0;
}