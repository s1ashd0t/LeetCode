class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        # Negative numbers are never palindromes (leading '-' breaks symmetry).
        # Numbers ending in 0 (except 0 itself) can't be palindromes either,
        # since a palindrome can't have a leading zero.
        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        reverted = 0
        while x > reverted:
            reverted = reverted * 10 + x % 10
            x //= 10

        # Even digit count: x == reverted
        # Odd digit count: middle digit is dropped from reverted, so x == reverted // 10
        return x == reverted or x == reverted // 10