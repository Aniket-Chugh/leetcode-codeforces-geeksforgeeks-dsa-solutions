class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        maxi = max(candies)
        ans=[]
        for n in candies:
            a = n + extraCandies
            if(a > maxi):
                ans.append(True)
            elif(a == maxi):
                ans.append(True)
            else:
                ans.append(False)

        return ans 
                 


        