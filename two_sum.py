class Solution:
    def twoSum(self, numbers, target):
        l=0
        
        n=len(numbers)
        r=n-1
        while l<r:
            total=numbers[l]+numbers[r]
            if total>target:
                r-=1
            elif total<target:
                l+=1
            else:
                return [l,r]
        return -1
a=Solution()
print(a.twoSum([2, 7, 11, 15],9))