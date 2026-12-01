// Last updated: 12/1/2026, 4:13:41 PM
1/**
2 * @param {number[]} nums
3 * @return {boolean}
4 */
5var isMonotonic = function(nums) {
6    if (nums[0] <= nums[nums.length - 1]){
7        let a = nums[0];
8        for(let i = 0; i < nums.length; i++){
9            if(nums[i] < a){
10                return false;
11            }
12            else{
13                a = nums[i]
14            }
15        }
16        return true;
17    }
18    else{
19        let a = nums[nums.length - 1];
20        for (let j = nums.length - 2; j >= 0; j--){
21            if(nums[j] < a){
22                return false
23            }
24            else{
25                a = nums[j]
26            }
27            
28        }
29        return true
30    }
31};