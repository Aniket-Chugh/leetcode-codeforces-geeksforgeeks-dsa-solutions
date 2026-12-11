class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:

        n = len(nums)

        left_products = [1] * n
        right_products = [1] * n
        answer = [1] * n

        
        for i in range(n):
            if i == 0:
                left_products[i] = 1
            else:
                left_products[i] = left_products[i - 1] * nums[i - 1]

        
        for i in range(n - 1, -1, -1):
            if i == n - 1:
                right_products[i] = 1
            else:
                right_products[i] = right_products[i + 1] * nums[i + 1]

        # Calculate final answer
        for i in range(n):
            answer[i] = left_products[i] * right_products[i]

        return answer