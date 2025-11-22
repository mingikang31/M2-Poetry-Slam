"""
bag_of_words.py
Mingi Kang 

A bag of words implementation for poem generation. BagOfWords is a class that converts a list of text documents into a dictionary representation, where each unique word is a key and its value is the count of occurrences across all documents.
"""

class BagOfWords:
    def __init__(self, words: list[str]):
        self.word_count = {}
        
        for word in words:
            if word in self.word_count:
                self.word_count[word] += 1
            else:
                self.word_count[word] = 1

    def get_word_count(self, word):
        """Get the count of a specific word in the bag of words."""
        return self.word_count.get(word, 0)

    def get_vocabulary(self):
        """Get the list of unique words in the bag of words."""
        return list(self.word_count.keys())

    def get_top_n_words(self, n, words_list):
        """Get the top N words by count from a filtered list of words."""
        filtered_word_count = {word: self.word_count[word] for word in words_list if word in self.word_count}
        sorted_words = sorted(filtered_word_count.items(), key=lambda x: x[1], reverse=True)
        return sorted_words[:n]