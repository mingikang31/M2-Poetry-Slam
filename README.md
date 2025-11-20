# Poetic Weave 
## M2: Poetry Slam
[CSCI 3725] Computational Creativity M2: Poetry Slam

- Mingi Kang

# Notes: 
Collaborative Human-Computer Poetry Generation 

Concept: You write a line, the system continues the poem. First, user provides the first line, system analyzes it (sentiments, themes, style), searches dataset for lines that would make good continuations, and generates a continuation line. User can accept, reject, or modify the line. This continues until poem is complete. 


### Strategies Implemented
1. N-gram Language Models (1-gram through 5-gram)
   - Builds statistical models from 13,000+ poems
   - Uses backoff strategy (5-gram -> 4-gram -> ... -> 1-gram)
   - Only looks at immediate preceding words (4-5 word window)

2. Template-based Generation
   - Extracts POS tag sequences as templates from corpus
   - Finds similar templates using hybrid similarity scoring
   - Fills templates with context words or random words

3. Hybrid Template + N-gram
   - Combines structural constraints (POS tags) with statistical word selection
   - Generates text matching both grammar patterns and n-gram probabilities


## Questions to consider: 
1. What **human cognitive traits** might you want your computational poet to exhibit? How could you measure these? (person)
2. What **contextual information** might inspire your computational poet? How might it move from inspiration to planning to creation? (process) 
3. What **effect/message** will it have? Surprising? Comedic? Persuasive? Uplifting? (press). 



# Dataset
https://www.kaggle.com/datasets/tgdivy/poetry-foundation-poems


The dataset I used contains 13,000+ poems from the Poetry Foundation website. Each poem has metadata such as title, poem content, poet, and tags. 


