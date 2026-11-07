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
// Build: rustc -o 2747_rs solution.rs && ./2747_rs
// -----------------------------------


struct Solution;

impl Solution{
    pub fn count_servers(n:i32, logs: Vec<Vec<i32>>, x: i32, queries: Vec<i32>) -> Vec<i32>{
        let q_len = queries.len();
        let logs_len = logs.len();

        // 1. Take the original index and sort by query time(r)
        let mut sorted_queries: Vec<(i32, usize)> = queries
            .into_iter()
            .enumerate()
            .map(|(i,q)| (q,i))
            .collect();
        
            sorted_queries.sort_unstable_by_key(|&(q,_)| q);

        // 2. Sort logs in ascending order by timestamp
        let mut sorted_logs = logs;
        sorted_logs.sort_unstable_by_key(|log| log[1]);

        let mut ans = vec![0; q_len];

        // servers are numbered from 1 to n.
        // a fixed-size array is used to record the number of requests.
        let mut cnt = vec![0; (n+1) as usize];
        let mut active_servers = 0;
        let mut j=0; // left
        let mut k=0; // right

        for (r, i) in sorted_queries{
            let l=r-x;

            // right: expanding window
            while k < logs_len && sorted_logs[k][1] <=r {
                let server_id = sorted_logs[k][0] as usize;
                if cnt[server_id] == 0 {
                    active_servers+=1;
                }
                cnt[server_id] +=1;
                k+=1;
            }

            // left: stricting window
            while j < logs_len && sorted_logs[j][1] <l {
                let server_id = sorted_logs[j][0] as usize;
                cnt[server_id] -= 1;
                if cnt[server_id] == 0 {
                    active_servers -= 1;
                }
                j += 1;
            }

            // ans[i] = total - #of servers of nonzero queries.
            ans[i] = n - active_servers;
        }
        ans
    }
}

fn main(){

    // Case 1
    let n1 = 3;
    let logs1 = vec![vec![2, 4], vec![2, 1], vec![1, 2], vec![3, 1]];
    let x1 = 2;
    let queries1 = vec![3, 4];
    let res1 = Solution::count_servers(n1, logs1, x1, queries1);
    assert_eq!(res1, vec![0,1]);
    println!("Case 1 passed: {:?}", res1);

    // Case 2
    let n2 = 3;
    let logs2 = vec![vec![1, 3], vec![2, 6], vec![1, 5]];
    let x2 = 5;
    let queries2 = vec![10, 11];
    let res2 = Solution::count_servers(n2, logs2, x2, queries2);
    assert_eq!(res2, vec![1, 2]);
    println!("Case 1 passed: {:?}", res2);

}