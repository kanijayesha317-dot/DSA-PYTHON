class Solution:
  def uniformArray(self, nums1: list[int]) -> bool:
    odds = [x for x in nums1 if x % 2 == 1]

    # If there are no odd numbers, nums1 is already all even.
    if not odds:
      return True

    min_odd = min(odds)

    # Every even number must be greater than min_odd so it can become odd via (x - min_odd >= 1).
    return all(x > min_odd for x in nums1 if x % 2 == 0)