// 2. Add Two Numbers (Medium)
// https://leetcode.com/problems/add-two-numbers/
// Tags: Linked List, Math, Recursion
// Approach:
//   - Traverse both linked lists simultaneously.
//   -  Use a dummy node to simplify the creation of the result list.
// Complexity: O(max(m,n)) time, O(max(m,n)s) extra space
// Build: gcc -std=c99 -Wall -o 0002_c solution.c && ./0002_c

#include <assert.h>
#include <stdio.h>
#include <stdlib.h>


// Definition for singly-linked list.
struct ListNode {
    int val;
    struct ListNode *next;
};

struct ListNode* addTwoNumbers(struct ListNode* l1, struct ListNode* l2) {
    struct ListNode dummy;
    dummy.val = 0;
    dummy.next = NULL;
    struct ListNode* current = &dummy;
    int carry = 0;
    
    while (l1 != NULL || l2 != NULL || carry != 0) {
        int val1 = (l1 != NULL) ? l1->val : 0;
        int val2 = (l2 != NULL) ? l2->val : 0;
        
        int total = val1 + val2 + carry;
        carry = total / 10;
        
        // Allocate memory for the new node
        current->next = (struct ListNode*)malloc(sizeof(struct ListNode));
        current->next->val = total % 10;
        current->next->next = NULL;
        
        current = current->next;
        
        if (l1 != NULL) l1 = l1->next;
        if (l2 != NULL) l2 = l2->next;
    }
    
    return dummy.next;
}

// ==========================================
// Helper functions for Test Cases
// ==========================================

struct ListNode* createList(int* arr, int size) {
    if (size == 0) return NULL;
    struct ListNode dummy;
    struct ListNode* current = &dummy;
    for (int i = 0; i < size; i++) {
        current->next = (struct ListNode*)malloc(sizeof(struct ListNode));
        current->next->val = arr[i];
        current->next->next = NULL;
        current = current->next;
    }
    return dummy.next;
}

int compareList(struct ListNode* head, int* expected, int size) {
    int i = 0;
    while (head != NULL && i < size) {
        if (head->val != expected[i]) return 0;
        head = head->next;
        i++;
    }
    return (head == NULL && i == size);
}

void freeList(struct ListNode* head) {
    while (head != NULL) {
        struct ListNode* temp = head;
        head = head->next;
        free(temp);
    }
}

// ==========================================
// Test Runner
// ==========================================

void runTest(int testNum, int* a, int sizeA, int* b, int sizeB, int* exp, int sizeExp) {
    struct ListNode* l1 = createList(a, sizeA);
    struct ListNode* l2 = createList(b, sizeB);
    
    struct ListNode* result = addTwoNumbers(l1, l2);
    
    int isCorrect = compareList(result, exp, sizeExp);
    if (!isCorrect) {
        printf("Test %d failed!\n", testNum);
        assert(isCorrect);
    }
    
    freeList(l1);
    freeList(l2);
    freeList(result);
}

int main() {
    // Test Case 1
    int a1[] = {2, 4, 3}; int b1[] = {5, 6, 4}; int e1[] = {7, 0, 8};
    runTest(1, a1, 3, b1, 3, e1, 3);
    
    // Test Case 2
    int a2[] = {0}; int b2[] = {0}; int e2[] = {0};
    runTest(2, a2, 1, b2, 1, e2, 1);
    
    // Test Case 3
    int a3[] = {9, 9, 9, 9, 9, 9, 9}; int b3[] = {9, 9, 9, 9}; int e3[] = {8, 9, 9, 9, 0, 0, 0, 1};
    runTest(3, a3, 7, b3, 4, e3, 8);
    
    // Test Case 4
    int a4[] = {1}; int b4[] = {2}; int e4[] = {3};
    runTest(4, a4, 1, b4, 1, e4, 1);
    
    // Test Case 5
    int a5[] = {5}; int b5[] = {5}; int e5[] = {0, 1};
    runTest(5, a5, 1, b5, 1, e5, 2);
    
    // Test Case 6
    int a6[] = {1, 8}; int b6[] = {0}; int e6[] = {1, 8};
    runTest(6, a6, 2, b6, 1, e6, 2);
    
    // Test Case 7
    int a7[] = {0}; int b7[] = {1, 8}; int e7[] = {1, 8};
    runTest(7, a7, 1, b7, 2, e7, 2);
    
    // Test Case 8
    int a8[] = {9, 9}; int b8[] = {1}; int e8[] = {0, 0, 1};
    runTest(8, a8, 2, b8, 1, e8, 3);
    
    // Test Case 9
    int a9[] = {1}; int b9[] = {9, 9}; int e9[] = {0, 0, 1};
    runTest(9, a9, 1, b9, 2, e9, 3);
    
    // Test Case 10 (Duplicate of 1)
    runTest(10, a1, 3, b1, 3, e1, 3);
    
    // Test Case 11
    int a11[] = {1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1};
    int b11[] = {5, 6, 4};
    int e11[] = {6, 6, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1};
    runTest(11, a11, 31, b11, 3, e11, 31);
    
    // Test Case 12
    runTest(12, b11, 3, a11, 31, e11, 31);
    
    // Test Case 13
    int a13[] = {9}; int b13[] = {9}; int e13[] = {8, 1};
    runTest(13, a13, 1, b13, 1, e13, 2);
    
    // Test Case 14
    int a14[] = {9, 9}; int b14[] = {9, 9}; int e14[] = {8, 9, 1};
    runTest(14, a14, 2, b14, 2, e14, 3);
    
    // Test Case 15
    int a15[] = {1, 2, 3}; int b15[] = {4, 5, 6}; int e15[] = {5, 7, 9};
    runTest(15, a15, 3, b15, 3, e15, 3);
    
    // Test Case 16
    int a16[] = {7, 8, 9}; int b16[] = {1, 2, 3}; int e16[] = {8, 0, 3, 1};
    runTest(16, a16, 3, b16, 3, e16, 4);
    
    // Test Case 17
    int a17[] = {1, 2, 3, 4, 5}; int b17[] = {6, 7, 8}; int e17[] = {7, 9, 1, 5, 5};
    runTest(17, a17, 5, b17, 3, e17, 5);

    printf("all tests passed\n");
    return 0;
}