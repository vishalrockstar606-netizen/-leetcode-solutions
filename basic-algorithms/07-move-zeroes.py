class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        position = 0

        for num in nums:
            if num != 0:
                nums[position] = num
                position += 1

        while position < len(nums):
            nums[position] = 0
            position += 1


if __name__ == "__main__":
    solution = Solution()

    nums1 = [0, 1, 0, 3, 12]
    solution.moveZeroes(nums1)
    print(nums1)

    nums2 = [0]
    solution.moveZeroes(nums2)
    print(nums2)