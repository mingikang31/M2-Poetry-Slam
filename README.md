# Poetic Weave 
[CSCI 3725] Computational Creativity M2: Poetry Slam
- Mingi Kang

## Overview 
The Poetic Weave is a collaborative computational creative system that co-creates poems with uses through an interactivce collaboration. Users begin by entering a starting sentence or phrase and the system generates five distinct continuation optinos. This back-and-forth continues until the user decides to complete the poem. This creates a unique combination of human creativity and machine-generated content, resulting in poems that reflect both human emotion and computational creativity.

## Approach
To generate poem continuation options, I implemented a combination of three different strategies: n-gram model, template-based generation, and a hybrid of the two. Each strategy offers a unique way to generate text, and by combining them, the system can produce more diverse and interesting continuations. 

### Strategies Implemented
1. N-gram Language Models (1-gram through 5-gram)
   - Builds statistical models from 13,000+ poems
   - Uses backoff strategy (5-gram -> 4-gram -> ... -> 1-gram)
   - Only looks at immediate preceding words (4-5 word window)

2. Template-based Generation
   - Extracts POS tag sequences as templates from corpus
   - Finds similar templates using hybrid similarity scoring
   - Fills templates with context words or random words
   - Uses difflib package's SequenceMatcher for tag sequence similarity between input and reference templates. 

3. Hybrid Template + N-gram
   - Combines structural constraints (POS tags) with statistical word selection
   - Generates text matching both grammar patterns and n-gram probabilities

## Generating Options 
There are three continuation options that generate 7 candidates each: 
1. N-gram Continuation: This option generates candidates purely based on the n-gram model. It predicts the next words based on the probabilities learned from the inspiring set. This option does not consider, part-of-speech or template matching. 
2. Template-based Continuation: This option generates candidates based on templates extracted from the inspiring set. It finds a template that closely matches the input's POS tag sequence and fills in the blanks using words from the inspiring set. These words are chosen based on the top 20 words that fit the required POS tag from the bag of words model built from the inspiring set.
3. Hybrid Continuation: This option combines both the n-gram model and template-based generation. It first finds the most similar template to the input and then fills in the blanks using the n-gram model to select words that match the POS tags while also considering the statistical probabilities from the n-gram model. This approach aims to be the best grammatical and coherence balance between the two methods. 

To select the best continuation options from the generated candidates, I used semantic similarity metrics. Specifically, I used gensim's glove-wiki-gigaword-50 word embeddings to compute the cosine similarity between the user's input and each candidate continuation. Simple coherence test of checking if there are any back to back repetitions, overall repetition count, and checking candidate does not start with the same word as the last word of the input. The five candidates with the highest similarity scores and passed the coherence test were selected as the final options presented to the user. This approach ensures that the generated continuations are contextually relevant to the user's input. 

## Metrics used for Evaluation 
To evaluate the overall generated poem, I used textblob and nrclex libraries to analyze sentiment and emotion. This analysis provides the polarity of a given poem (positive, negative, neutral) as well as the emotion (anger, joy, trust, etc.) for the entire poem. This feedback helps users understand the emotional tone of their collaboratively created poems.

## Dataset
https://www.kaggle.com/datasets/tgdivy/poetry-foundation-poems

The dataset I used contains 13,000+ poems from the Poetry Foundation website. Each poem has metadata such as title, poem content, poet, and tags. These poems is used to train the n-gram models and extract templates for the template-based generation strategy. 

## Technology Stack 
- Python and Flask for backend poem generation logic and API. React, CSS, Vite, and JavaScript XML for frontend user interface.

## How to Set Up and Run 
1. Clone the repository to your local machine.
2. Run initialize.py to set up the models and save them as pickle files:
```
python initialize.py
```

3. Navigate to the `frontend-poem` directory.
```
cd frontend-poem
```

4. Install the required dependencies using npm:

```
npm install
```

5. Start the React development server:
```
npm start dev 
```

6. Open your web browser and go to `http://localhost:____` 

7. To run the Flask backend, navigate to the root directory and run:
```
python api.py
```

8. Ensure that the frontend is configured to communicate with the backend API.



## File Structure 
- `frontend-poem/`: React frontend for user interaction
- `frontend-poem/src/interactive_poems.jsx`: Main React component for poem interaction
- `frontend-poem/src/interactive_poems.css`: CSS styles for the React frontend

- `Project_Documents/`: avatar image, portrait images, pitch day file, exhibition day file. Images were produced using Google Gemini AI image generator. 
- `api.py`: Flask backend for poem generation
- `bag_of_words.py`: Builds bag of words model from corpus
- `evaluate.py`: Evaluates generated poems using sentiment and emotion analysis
- `initialize.py`: Initializes models and save to pickle to be used by API 
- `interactive_poet.py`: Main poem generation logic combining all strategies
- `ngram.py`: Implements n-gram model training and generation
- `poetry_session.py`: Manages user sessions and poem state
- `template.py`: Implements template extraction and functions for template-based generation
- `text_preprocessor.py`: Cleans and tokenizes poems from csv dataset from Poetry Foundation
- `utils.py`: Utility functions for saving and loading objects

## Questions to Consider: 

### 1. Challenges faced during the project
The most challenging aspect of this project was integrating multiple text generation strategies into a cohesive system. Each strategy had its own strengths and weaknesses, and finding the right balance and interaction between them was the hardest part. Additionally, making sure that the generated continuations were coherent and contextually relevant to the user's input was a significant challenge. As you see in the generated options, some continuations may not make complete sense or random. Addressing this issue would be a key area for future improvement. Beyond that, the utilization of frontend and backend challenged me as I have not used fullstack development in a while. While I have experience with Flask and React from previous work, having to review my knowledge of fullstack development was a challenge as I have focused on Python/ML development for the past year. However, this project allowed me to refresh my skills and learn to integrate both sides effectively. Furthermore, this project had multiple components including data preprocessing, model creation, API development, frontend design, and user interaction. Managing all of these components and how they fit together was a complex task that I had to draft on paper and plan out before implementation. In the future, I hope to manage my time better as I was not able to submit the deliverables on time. It is something I will work on improving in future project and for class. 

### 2. Three scholarly papers that influenced this project

Three scholarly papers in computer science that inspired your approach, and how. 

1. Introducing Aspects of Creativity in Automatic Poetry Generation by Brendan Bena and Jugal Kalita (2019)
- This paper discusses the approach of using fine-tune GPT-2 to downstream task of poetry generation and their system is able to produce poems that have emotions. To generate poems with emotions, they used sub-corpus for various emotions to pre-train the GPT-2 model. This inspired me to think about how I can incorporate emotional analysis into my poem generation system. Even though I did not use a llm like GPT-2, I was able to implement sentiment and emotion analysis using textblob and nrclex libraries to provide feedback on the emotional tone of the generated poem. 

2. Detection and Measurement of Syntactic Templates in Generated Text by Chantal Shaib, Yanai Elazar, Junyi Jessy Li (2024)
- This paper proposes a method for evaluating diversity in generated text by measuring the use of synthetic templates. They show that LLMs tend to produce text that follow tamples that are found in pre-training data and that a majority of the templates are not learned from the fine-tuning data. This paper inspired me to think about the importance of templates in text generation and how I can use templates to guide the generation process. This led me to implement a template-based generation strategy in my project, where I extract POS tag sequences as templates from the corpus and use them to generate continuation options.

3. An Overview of Bag of Words; Importance, Implementation, Applications, and Challenges by Wisam Abdulaziz, Musa M.Ameen (2019). 
- This paper provides a comprehensive overview of the applications of Bag of Words (BoW) model in other tasks than NLP. In image recognition and classification, BoW is used to classify visual data with techniques to estimate semantic and geometrical attributes, detect and localize object. It discusses some applications of BoW being in text classification, image classification, object detection, event recognition, and more. Although this paper does not directly relate to poetry generation, it showed me how versatile the BoW model is and inspired me to use it in my template based generation strategy. I implemented a BoW model to build a vocabulary of words from the inspiring set, which I then used to fill in the templates during the generation process. This paper was one that I found very interesting and made me think about other potential applications of BoW in creative tasks.



### 3. Results of Audience Interaction Metric 
As expected of the design of this project, people were able to interact with the system and create unique poems. Many classmates found the co-creation very interesting and a good approach to making sure the output poem is somewhat coherent as they can guide at least half of the generation. The click and choose method of the generated continuation options made it easy for users to interact and classmates commented it was a good interaction method. An area I would like to improve is the quality of the generated options as many were not very coherent or made sense. In the future, I would like to improve the generation strategies to produce better quality options. Some additional feature suggestions were incorporating rhyme schemes or themes to guide the generation. Overall, the audience interaction was successful in engaging users to co-create poems with the system. 