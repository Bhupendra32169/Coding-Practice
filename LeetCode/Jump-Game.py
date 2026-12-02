LeetCode 45 Jump Game2

class Solution:
    def jump(self, nums: list[int]) -> int:
        max_reach=0
        current_end=0
        count=0
        for i in range(len(nums)-1):
            max_reach=max(max_reach,i+nums[i])
            if i==current_end:
                count+=1
                current_end=max_reach
        return count
