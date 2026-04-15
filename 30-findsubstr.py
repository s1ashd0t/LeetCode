class Solution(object):
    def findSubstring(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: List[int]
        """
        from collections import Counter

        if not s or not words:
            return []

        word_len = len(words[0])
        num_words = len(words)
        total_len = word_len * num_words
        n = len(s)

        if n < total_len:
            return []

        word_count = Counter(words)
        result = []

        # Sliding window, one pass per starting offset (0..word_len-1)
        for offset in range(word_len):
            left = offset
            count = 0
            window = Counter()

            for right in range(offset, n - word_len + 1, word_len):
                word = s[right:right + word_len]

                if word in word_count:
                    window[word] += 1
                    count += 1

                    # Too many of this word, shrink from the left until valid
                    while window[word] > word_count[word]:
                        left_word = s[left:left + word_len]
                        window[left_word] -= 1
                        count -= 1
                        left += word_len

                    if count == num_words:
                        result.append(left)
                        # Slide window forward by one word to look for next match
                        left_word = s[left:left + word_len]
                        window[left_word] -= 1
                        count -= 1
                        left += word_len

                else:
                    # Word not in words at all, window can't include it, reset
                    window.clear()
                    count = 0
                    left = right + word_len

        return result