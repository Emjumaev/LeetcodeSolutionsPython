class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        hash_set = set(sentence)

        for letter in string.ascii_lowercase:
            if letter not in hash_set:
                return False

        return True
