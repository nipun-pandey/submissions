class Solution {
public:
    int majorityElement(vector<int>& nums) {
        sort(nums.begin(), nums.end());
        int n = nums.size();
        if (n == 1) return nums[0];

        int count = 1;
        int com = nums[0];
        for (int i = 1; i < n; i++) {
            if (nums[i] == com) {
                count++;
            } else {
                com = nums[i];
                count = 1;
            }
            if (count > n / 2) {
                return nums[i];
            }
        }
        return 0;
    }
};