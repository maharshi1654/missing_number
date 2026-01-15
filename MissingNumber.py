nums=[0,1,2,3,5]
nums.sort()
if not nums or nums[0]!=0:
    print(0)
else:
    for i in range(1,len(nums)):
        if nums[i]-nums[i-1]!=1:
            print(nums[i]-1)
            break
        else:
            if i==len(nums)-1:
                print(nums[-1]+1)