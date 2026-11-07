// 2747. Count Zero request servers (Medium)
// https://leetcode.com/problems/count-zero-request-servers
// Tags: Array, Hash Table, Sliding Window, sorting
// Approach: 
//       Sort queries with original indices and logs by timestamp.
//       Maintain active server frequencies in interval [q-x, q]
//       using a two-pointer sliding window and Coounter.
// Complexity: 
//      Time: O(Q log Q + L log L) #Q: length of queries, L length of logs
//      Space: O(Q+L)
// Build: gcc -std=c99 -Wall -o 2747_c solution.c && ./2747_c
// -----------------------------------

#include <stdio.h>
#include <stdlib.h>
#include <assert.h>

typedef struct{
    int val;
    int idx;
} QueryInfo;

typedef struct{
    int server;
    int time;
} LogInfo;

// function for comparison according to `query time`
int compareQueries(const void* a, const void* b){
    return ((QueryInfo*)a)->val - ((QueryInfo*)b)->val;
}

// function for comparison according to `log time`
int compareLogs(const void* a, const void* b){
    return ((LogInfo*)a)->time - ((LogInfo*)b)->time;
}

int* countServers(int n, int** logs, int logsSize, int* logsColSize, int x, int* queries, int queriesSize, int* returnSize){
    QueryInfo* sorted_queries = (QueryInfo*)malloc(queriesSize*sizeof(QueryInfo));
    for (int i=0; i<queriesSize; i++){
        sorted_queries[i].val = queries[i];
        sorted_queries[i].idx = i;
    }
    qsort(sorted_queries, queriesSize, sizeof(QueryInfo), compareQueries);

    LogInfo* sorted_logs = (LogInfo*)malloc(logsSize*sizeof(LogInfo));
    for(int i=0; i<logsSize; i++){
        sorted_logs[i].server = logs[i][0];
        sorted_logs[i].time = logs[i][1];
    }
    qsort(sorted_logs, logsSize, sizeof(LogInfo), compareLogs);

    int* ans = (int*)malloc(queriesSize*sizeof(int));
    *returnSize = queriesSize;

    int* cnt = (int*)calloc(n+1, sizeof(int));
    int active_servers = 0;
    int j=0, k=0;

    for (int q=0; q<queriesSize; q++){
        int r = sorted_queries[q].val;
        int i = sorted_queries[q].idx;
        int l = r-x;

        //expanding the right
        while(k < logsSize && sorted_logs[k].time <=r){
            int s = sorted_logs[k].server;
            if(cnt[s] ==0){
                active_servers++;
            }
            cnt[s]++;
            k++;
        }

        //stricting the left
        while(j<logsSize && sorted_logs[j].time<l){
            int s = sorted_logs[j].server;
            cnt[s]--;
            if(cnt[s]==0){
                active_servers--;
            }
            j++;
        }

        ans[i] = n-active_servers;
    }

    free(sorted_queries);
    free(sorted_logs);
    free(cnt);

    return ans;
}


int main(){
    int n=3, x=5;
    int logsSize = 3, queriesSize=2;
    int returnSize;

    int row0[] = {1,3};
    int row1[] = {2,6};
    int row2[] = {1,5};
    int* logs[] = {row0, row1, row2};
    int logsColSize[] = {2, 2, 2};
    int queries[] ={10,11};
    int* res = countServers(n, logs, logsSize, logsColSize, x, queries, queriesSize, &returnSize);

    assert(res[0]==1);
    assert(res[1]==2);
    printf("C version test passed! res: [%d, %d]\n", res[0], res[1]);

    free(res);
    return 0;
}