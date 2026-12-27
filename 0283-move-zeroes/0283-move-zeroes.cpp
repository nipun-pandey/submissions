class Solution {
public:
    void moveZeroes(vector<int>& nums) {
        int i=0;
        int j=0;
        while(j!=nums.size()){
            if(nums[i]==0 && nums[j]==0){
                j++;
            }
            //if(nums[j]!=0 && nums[i]==0){
            else{
                swap(nums[i],nums[j]);
                i++,j++;
            }
        }
    }
};