class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        # we will take 2 pointers.
        # here clearly - as the list is in ascending order- the (target - left side "aka= the maximum" should be less or equal to the element on the right
        # .. if it's equal.. taht means we have the 2 numbers we are looking for.. 
        ## if it's less than the element on the right, that means we are looking at a big number from the left, we should pass to the number just before
        ## otherwise: it's greater.. that means we can't get the sum 

        # exp [1, 2, 3, 4], target = 3

        ## target - left : = 3-4= -1; -1< 1 ... we should move to the left
         ## target-next left: 3-3= 0 < 1.. we should move to the left another time
            # 3- 2= 1 = 1.. we got it 
            # we return 

        ## but i think this won't work 
            # let's say the list is [1, 2, 3, 6] target is 5
            # 5-6 = -1 < 1.. we go left 
            # 5-3= 2 > 1... now the right should go right.. we should compare with r+1
            # 5-3= 2= 2 
        l, r= 0, len(numbers) - 1
        while l<r:
            if (target - numbers[r] < numbers[l]):
                r-=1
            elif (target - numbers[r] == numbers[l]):
                return [l+1, r+1] 
            else: 
                l+=1

        

