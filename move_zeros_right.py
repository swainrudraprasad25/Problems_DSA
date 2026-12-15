class Solution:
    def moveZeroes(self, nums):
        n=len(nums)
        i=0
        j=0
        while (i<n and nums[i]!=0):
            i+=1
        j=i+1
        while (j<n and nums[j]==0):
            j+=1
        while (i<n and j<n):
            nums[i],nums[j]=nums[j],nums[i]
            while (i<n and nums[i]!=0):
                i+=1
            while (j<n and nums[j]==0):
                j+=1
            
        return nums 
a=Solution()
print(a.moveZeroes([0, 1, 0, 3, 12]))