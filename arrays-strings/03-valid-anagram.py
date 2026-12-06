
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)

if __name__ == "__main__":
    solution = Solution()

    print(solution.isAnagram("anagram", "nagaram"))
    print(solution.isAnagram("a", "ab"))