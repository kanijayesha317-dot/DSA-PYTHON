class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        min_sum = 0
        max_sum = 0

        stack = []

        # Calculate contribution as minimum
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] >= nums[i]):
                j = stack.pop()
                left = stack[-1] if stack else -1
                right = i

                min_sum += nums[j] * (j - left) * (right - j)

            if i < n:
                stack.append(i)

        stack = []

        # Calculate contribution as maximum
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] <= nums[i]):
                j = stack.pop()
                left = stack[-1] if stack else -1
                right = i

                max_sum += nums[j] * (j - left) * (right - j)

            if i < n:
                stack.append(i)

        return max_sum - min_sum