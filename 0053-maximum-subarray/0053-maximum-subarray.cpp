class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        int max_sum = 0;
        int pre_sum = 0;
        int neg_sum = INT_MIN;
        int i=0;
        for(i=0;i<nums.size();i++){
            neg_sum = max(nums[i],neg_sum);
            if(nums[i]>0)
                break;
        }
        if(i==nums.size()){
            return neg_sum;
        }
        for(int i=0; i<nums.size();i++){
            pre_sum +=nums[i];
            max_sum = max(max_sum,pre_sum);
            if(pre_sum<0)pre_sum=0;
        }
        return max_sum;
    }
};