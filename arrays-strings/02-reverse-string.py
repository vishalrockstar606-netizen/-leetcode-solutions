class Solution:
    def reverseString(self, s):
        s.reverse()


if __name__ == "__main__":
    solution = Solution()
    chars1 = ["h", "e", "l", "l", "o"]
    solution.reverseString(chars1)
    print(chars1)

    chars2 = ["A"]
    solution.reverseString(chars2)
    print(chars2)