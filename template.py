"""
template.py
Mingi Kang

A template generator for poem generation. TemplateGenerator is a class that extracts part-of-speech (POS) tag sequences from a given set of sentences to create templates. It can get random templates, find the closest matching template for a given text, and fill templates with context words or random words based on POS tags. 
"""
import string
import nltk 
from nltk import pos_tag, word_tokenize
import random 
from difflib import SequenceMatcher 
from bag_of_words import BagOfWords
from utils import load_from_pickle, save_to_pickle

class TemplateGenerator: 

    def __init__(self, sentences, all_words):
        self.pos_tags_dict = {
            'CC': 'coordinating conjunction',
            'CD': 'cardinal digit',
            'DT': 'determiner',
            'EX': 'existential there',
            'FW': 'foreign word',
            'IN': 'preposition/subordinating conjunction',
            'JJ': 'adjective',
            'JJR': 'adjective, comparative',
            'JJS': 'adjective, superlative',
            'LS': 'list marker',
            'MD': 'modal',
            'NN': 'noun, singular',
            'NNS': 'noun plural',
            'NNP': 'proper noun, singular',
            'NNPS': 'proper noun, plural',
            'PDT': 'predeterminer',
            'POS': 'possessive ending',
            'PRP': 'personal pronoun',
            'PRP$': 'possessive pronoun',
            'RB': 'adverb',
            'RBR': 'adverb, comparative',
            'RBS': 'adverb, superlative',
            'RP': 'particle',
            'TO': 'to',
            'UH': 'interjection',
            'VB': 'verb, base form',
            'VBD': 'verb, past tense',
            'VBG': 'verb, gerund/present participle',
            'VBN': 'verb, past participle',
            'VBP': 'verb, sing. present, non-3d',
            'VBZ': 'verb, 3rd person sing. present',
            'WDT': 'wh-determiner',
            'WP': 'wh-pronoun',
            'WP$': 'possessive wh-pronoun',
            'WRB': 'wh-adverb'
        }

        self.sentences = sentences
        self.words = all_words
        self.bag_of_words = load_from_pickle("Pickle/bag_of_words.pkl")

        self.word_pos_tags = self.initialize_pos_tags()
        self.sentence_pos_tags = self.initialize_sentence_pos_tags()
        
    def fill_template(self, template, context_words):
        """Fill the given template with words from bag of words based on POS tags and top words"""
        context_words = word_tokenize(context_words)

        filled_sentence = []
        for tag in template:
            if tag in string.punctuation:
                filled_sentence.append(tag)
                continue

            top_words = self.bag_of_words.get_top_n_words(20, self.word_pos_tags.get(tag, []))
            if top_words:
                chosen_word = random.choice(top_words)[0]
                filled_sentence.append(chosen_word)
            else:
                random_tag = random.choice(list(self.word_pos_tags.keys()))
                chosen_word = random.choice(self.word_pos_tags[random_tag])                    
                filled_sentence.append(chosen_word)
            
        return ' '.join(filled_sentence)
        
    def initialize_pos_tags(self):
        """Intialize Pos tags and their corresponding words from inspiring set"""
        tags = pos_tag(self.words)
        word_pos_tags = {}

        for word, tag in tags:
            if tag not in word_pos_tags:
                word_pos_tags[tag] = [word]
            else: 
                word_pos_tags[tag].append(word)
        return word_pos_tags

    def initialize_sentence_pos_tags(self):
        """Initialize Pos tags for sentences"""
        sentence_pos_tags = [] 
        
        for sentence in self.sentences: 
            tags = pos_tag(word_tokenize(sentence))
            tag_list = [tag for word, tag in tags]
            sentence_pos_tags.append(tag_list)
        return sentence_pos_tags

    def get_pos_tag_description(self, tag):
        """Get description for a given POS tag"""
        return self.pos_tags_dict.get(tag, "Unknown tag")

    def get_words_for_tag(self, tag, n = 5):
        """Get n random words for a given POS tag"""
        if tag not in self.word_pos_tags:
            return []
        return random.sample(self.word_pos_tags[tag], n)

    def get_random_template(self, n = 15):
        """Generate a random template based on part-of-speech tags from inspiring set"""
        random_template = random.choice(self.sentence_pos_tags)
        while len(random_template) < n and len(random_template) > 6:
            random_template = random.choice(self.sentence_pos_tags)
        return random_template

    def find_closest_template(self, text):
        """Find the closest matching template for the given text based on POS tag sequence"""
        words = word_tokenize(text)
        pos_tags = pos_tag(words)
        input_tag_sequence = [tag for word, tag in pos_tags]
        
        closest_template = None
        closest_distance = -1

        for i, sentence_tags in enumerate(self.sentence_pos_tags):
            distance = self.calculate_tag_distance(input_tag_sequence, sentence_tags)
            if distance > closest_distance:
                closest_distance = distance
                closest_template = sentence_tags

        return closest_template

    def calculate_tag_distance(self, tags1, tags2):
        """Calculate distance between two tag sequences."""
        matcher = SequenceMatcher(None, tags1, tags2)
        sequence_sim = matcher.ratio()
        set1, set2 = set(tags1), set(tags2)
        jaccard_sim = len(set1 & set2) / len(set1 | set2)
        return 0.6 * sequence_sim + 0.4 * jaccard_sim
