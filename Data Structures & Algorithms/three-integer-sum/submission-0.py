class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()                                  # 1
        res = []

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:     # 4: same first number
                continue

            left, right = i + 1, len(nums) - 1       # 2
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total > 0:
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    res.append([nums[i], nums[left], nums[right]])
                    left += 1                        # 3
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1                    # 4: same second number

        return res                                   # 5