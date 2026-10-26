// 1. Two Sum (Easy)
// https://leetcode.com/problems/two-sum/
// Tags: Array, Hash Table
// Status: local tests pass
// Approach: brute force, try every pair i < j
// Complexity: O(n^2) time, O(1) extra space
// Build: gcc -std=c99 -Wall -o build/0001_c 0001-two-sum/solution.c && ./build/0001_c

#include <assert.h>
#include <stdio.h>
#include <stdlib.h>

int* twoSum(int* nums, int numsSize, int target, int* returnSize) {
    for (int i=0; i<numsSize; i++){
        for (int j=i+1; j<numsSize; j++){
            if (nums[i]+nums[j] == target){
                int* result = (int*)malloc(2*sizeof(int));
                if (result == NULL) return NULL;

                result[0]=i;
                result[1]=j;
                *returnSize = 2;
                return result;
            }
        }
    }
    *returnSize = 0;
    return NULL;
}

static void check(int* nums, int numsSize, int target, int i, int j){
    int returnSize = 0;
    int* result = twoSum(nums, numsSize, target, &returnSize);
    assert(result != NULL && returnSize == 2);
    assert(result[0] == i && result[1] == j);
    free(result);
}

int main(){
    check((int[]){2, 7, 11, 15}, 4, 9, 0, 1);
    check((int[]){3, 2, 4}, 3, 6, 1, 2);
    check((int[]){3, 3}, 2, 6, 0, 1);               // the same value twice
    check((int[]){-1, -2, -3, -4, -5}, 5, -8, 2, 4); // negative numbers

    printf("all tests passed\n");
    return 0;
}
