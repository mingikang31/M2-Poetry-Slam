import string
import nltk 
from nltk import pos_tag, word_tokenize
import random 
from difflib import SequenceMatcher # used to calculate similarity between tag sequences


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

        self.word_pos_tags = self.initialize_pos_tags()
        self.sentence_pos_tags = self.initialize_sentence_pos_tags()
        
    def fill_template(self, template, context_words):
        """Fill the given template with words from context_words based on POS tags"""

        context_words = word_tokenize(context_words)

        filled_sentence = []
        context_pos_tags = pos_tag(context_words)
        context_word_dict = {}

        for word, tag in context_pos_tags:
            if tag not in context_word_dict:
                context_word_dict[tag] = [word]
            else:
                context_word_dict[tag].append(word)

        for tag in template:
            if tag in string.punctuation:
                filled_sentence.append(tag)
                continue
            if tag in context_word_dict and context_word_dict[tag]:
                chosen_word = random.choice(context_word_dict[tag])
                filled_sentence.append(chosen_word)
            else:
                # If no matching word in context, use a random word from the inspiring set
                if tag in self.word_pos_tags:
                    chosen_word = random.choice(self.word_pos_tags[tag])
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
        assert tag in self.word_pos_tags, f"Tag {tag} not found in word_pos_tags"
        """Get n random words for a given POS tag"""
        return random.sample(self.word_pos_tags[tag], min(n, len(self.word_pos_tags[tag])))

    def get_random_template(self, n = 5):
        """Generate a random template based on part-of-speech tags from inspiring set"""

        random_template = random.choice(self.sentence_pos_tags)

        while len(random_template) < n:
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
        """Hybrid: order similarity + tag overlap"""
        matcher = SequenceMatcher(None, tags1, tags2)
        sequence_sim = matcher.ratio()
        
        set1, set2 = set(tags1), set(tags2)
        jaccard_sim = len(set1 & set2) / len(set1 | set2)
        
        return 0.6 * sequence_sim + 0.4 * jaccard_sim


## Test code to create and save TemplateGenerator ###
if __name__ == "__main__":
    from text_preprocessor import TextPreprocessor
    from utils import load_from_pickle, save_to_pickle
    textpreprocessor = load_from_pickle("Pickle/preprocessor.pkl")


    sentences = [] 
    for i in range(len(textpreprocessor.poems)):
        sentences.extend(textpreprocessor.poems[i]["sentences"])

    print(f"Total sentences: {len(sentences)}")
    

    template_generator = TemplateGenerator(
        sentences=sentences,
        all_words=set(textpreprocessor.all_words)
    )
    print("created template generator")

    save_to_pickle(template_generator, "Pickle/template_generator.pkl")
    print("TemplateGenerator pickle file created.")


### Test code to show outputs ###
if __name__ == "__main__":
    from text_preprocessor import TextPreprocessor
    from utils import load_from_pickle, save_to_pickle
    textpreprocessor = load_from_pickle("Pickle/preprocessor.pkl")


    # sentences = [] 
    # # for i in range(len(textpreprocessor.poems)):
    # for i in range(4000):
    #     sentences.extend(textpreprocessor.poems[i]["sentences"])

    # print(f"Total sentences: {len(sentences)}")
    

    # template_generator = TemplateGenerator(
    #     sentences=sentences,
    #     all_words=set(textpreprocessor.all_words)
    # )

    template_generator = load_from_pickle("Pickle/template_generator.pkl")
    print("loaded template generator")
    


    print(template_generator.word_pos_tags['NN'][:5])  # Print first 5 nouns

    print() 
    print(template_generator.sentence_pos_tags[:5])

    random_template = template_generator.get_random_template(n=7)
    print()
    print(random_template)

    test_sentence = "The sun sets over the tranquil sea. How can we see?"

    closest_template = template_generator.find_closest_template(test_sentence)
    print()
    print(f"Input sentence: {test_sentence}")
    print(f"Closest template: {closest_template}")

    tag = "NN"  # Example tag
    words_for_tag = template_generator.get_words_for_tag(tag, n=10)
    print()
    print(f"Random words for tag {tag}: {words_for_tag}")

    filled_sentence = template_generator.fill_template(closest_template, test_sentence)
    print(filled_sentence)