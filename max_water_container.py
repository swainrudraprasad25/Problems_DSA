def max_water_container(nums):
    n=len(nums)
    ans=0
    l=0
    r=n-1
    while l<r:
       
        if nums[l]<nums[r]:
            a=r-l
            b=min(nums[l],nums[r])
            ans=max(ans,a*b)
            l+=1
        else:
            a=r-l
            b=min(nums[l],nums[r])
            ans=max(ans,a*b)
            r-=1
    return ans


print(max_water_container([1, 8, 6, 2, 5, 4, 8, 3, 7]))