class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)

        prefix = 0
        min_diff = float('inf')
        answer = 0

        for i in range(n):
            prefix += nums[i]

            left_avg = prefix // (i + 1)

            right_avg = 0 if i == n - 1 else (total - prefix) // (n - i - 1)

            diff = abs(left_avg - right_avg)

            if diff < min_diff:
                min_diff = diff
                answer = i

        return answer