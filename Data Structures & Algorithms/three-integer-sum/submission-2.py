class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res=[]
        ## we should return all the triplets 
        ## we want nums[i]+nums[j]+ nums[k] =0
        # two pointers problem, one more time..

        #@ left et left+1 avec right.. 
        ## first we should sort them and also get unique elements 
        nums.sort()

        # what i will do, is that i will take the one on the left and take it as a ref.. 
        # then take 2 pointers starting from the left + 1 and the right... and look for the 2 numbers that make up the first..
        ## so we should chek if [a, b, c, d, e, f, g, h, i, j, k]
        # # b+k > a.. otherwise.. i should move the left to the next.. 
        for i in range(len(nums)):
            if i>0 and nums[i] == nums[i-1]:
                continue

            left, right= i+1, len(nums) - 1

            while left < right:
                threeSum= nums[i] + (nums[left] + nums[right])
                if(threeSum < 0):
                    ## that means the left is so little, we should go to the next one
                    left+=1
                elif(threeSum > 0):
                    right-=1
                else: ## that means = 0
                    res.append([nums[i], nums[left], nums[right]])
                    ## and go look for others.. (remember that we still got left< right)
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
            print(res)
        return res                   
