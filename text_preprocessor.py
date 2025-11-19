"""
text_preprocessor.py
Mingi Kang

A text preprocessor for poem data. The TextPreprocessor class loads poem data from a CSV file, cleans the text, extracts lines and sentences, and identifies keywords for each poem.
"""

import pandas as pd
import re 
import nltk 
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords


class TextPreprocessor: 
    def __init__(self, data_path):
        self.data_path = data_path 
        self.poems = [] 
        self.all_words = []


        # Useful NLTK downloads
        self.stopwords = set(stopwords.words('english'))

        self.load_data() # Initialize poems on creation

        for poem in self.poems:
            lines, sentences = self.extract_lines_and_sentences(poem["content"])
            poem["lines"] = lines
            poem["sentences"] = sentences
            poem["all_words"] = self.get_all_words(poem["content"])
            poem["keywords"] = self.get_keywords(poem["content"], num_keywords=10)
            self.all_words.extend(poem["all_words"])

    def load_data(self):
        df = pd.read_csv(self.data_path)
        

        for idx, row in df.iterrows():
            poem_content = row["Poem"]
            title = row["Title"]
            poet = row["Poet"]

            cleaned_title = self.clean_text(title)
            cleaned_poem = self.clean_text(poem_content)
            cleaned_poet = self.clean_text(poet)

            self.poems.append(
                {
                    "title": cleaned_title,
                    "poet": cleaned_poet,
                    "content": cleaned_poem
                }
            )
        print(f"Loaded {len(self.poems)} poems.")
        return self.poems 

    def extract_lines_and_sentences(self, poem):
        lines = poem.split("\n")

        cleaned_lines = [] 


        for line in lines:
            line = line.strip() 
            cleaned_lines.append(line)

        
        sentences = " ".join(poem.split())
        sentences = sent_tokenize(sentences)
        return cleaned_lines, sentences

    def get_all_words(self, text):
        words = word_tokenize(text.lower())
        filtered_words = [word for word in words if word.isalnum() and word not in self.stopwords]
        return filtered_words

    def get_keywords(self, text, num_keywords = 10):
        words = word_tokenize(text.lower())
        filtered_words = [word for word in words if word.isalnum() and word not in self.stopwords]

        word_freq = {}
        for word in filtered_words:
            if word in word_freq:
                word_freq[word] += 1
            else:
                word_freq[word] = 1
        sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        keywords = [word for word, freq in sorted_words[:num_keywords]]
        return keywords
            
        
    def clean_text(self, text):
        if text is None or text == "":
            return None 

        text = text.strip()
        text = re.sub(r' +', ' ', text)
        text = re.sub(r'\n\s*\n', '\n\n', text)
        text = re.sub(r'\n(?!\n)', '\n', text)
    
        return text

"""
Poem Example Output, first poem in dataset  

Poem:  {
    'title': 
        'Objects Used to Prop Open a Window', 
    'poet': 
        'Michelle Menting', 
    'content': 
        "Dog bone, stapler,\r\n\ncribbage board, garlic press\r\n\n because this window is loose—lacks\r\n\nsuction, lacks grip.\r\n\nBungee cord, bootstrap,\r\n\ndog leash, leather belt\r\n\n because this window had sash cords.\r\n\nThey frayed. They broke.\r\n\nFeather duster, thatch of straw, empty\r\n\nbottle of Elmer's glue\r\n\n because this window is loud—its hinges clack\r\n\nopen, clack shut.\r\n\nStuffed bear, baby blanket,\r\n\nsingle crib newel\r\n\n because this window is split. It's dividing\r\n\nin two.\r\n\nVelvet moss, sagebrush,\r\n\nwillow branch, robin's wing\r\n\n because this window, it's pane-less. It's only\r\n\na frame of air.", 'lines': ['Dog bone, stapler,', 'open, clack shut.', 'single crib newel', 'in two.', 'a frame of air.'], 
    'sentences': 
        ['Dog bone, stapler, cribbage board, garlic press because this window is loose—lacks suction, lacks grip.', 'Bungee cord, bootstrap, dog leash, leather belt because this window had sash cords.', 'They frayed.', 'They broke.', "Feather duster, thatch of straw, empty bottle of Elmer's glue because this window is loud—its hinges clack open, clack shut.", 'Stuffed bear, baby blanket, single crib newel because this window is split.', "It's dividing in two.", "Velvet moss, sagebrush, willow branch, robin's wing because this window, it's pane-less.", "It's only a frame of air."], 
    'all_words': 
        ['dog', 'bone', 'stapler', 'cribbage', 'board', 'garlic', 'press', 'window', 'suction', 'lacks', 'grip', 'bungee', 'cord', 'bootstrap', 'dog', 'leash', 'leather', 'belt', 'window', 'sash', 'cords', 'frayed', 'broke', 'feather', 'duster', 'thatch', 'straw', 'empty', 'bottle', 'elmer', 'glue', 'window', 'hinges', 'clack', 'open', 'clack', 'shut', 'stuffed', 'bear', 'baby', 'blanket', 'single', 'crib', 'newel', 'window', 'split', 'dividing', 'two', 'velvet', 'moss', 'sagebrush', 'willow', 'branch', 'robin', 'wing', 'window', 'frame', 'air'], 
    'keywords': 
        ['window', 'dog', 'clack', 'bone', 'stapler', 'cribbage', 'board', 'garlic', 'press', 'suction']
}

"""