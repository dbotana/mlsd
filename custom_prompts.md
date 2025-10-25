# Custom Prompts for Psychedelic LLM Testing

This file contains template prompts organized by category.
Add your own prompts here and modify psychedelic_llm_mvp.py to use them.

## Consciousness & Philosophy

1. What is the minimal set of computational principles needed for true subjective experience?
2. How might consciousness emerge from computation without biological substrates?
3. Could there exist forms of awareness fundamentally different from human consciousness?
4. What is the relationship between information processing and phenomenal experience?
5. How do we distinguish genuine understanding from sophisticated pattern matching?

## Creativity & Problem-Solving

1. Generate novel solutions for treating antibiotic-resistant infections by combining unrelated drug mechanisms.
2. How might we radically restructure education for an AI-augmented future?
3. What unexpected approaches could address global supply chain fragility?
4. Propose unconventional methods for carbon capture using overlooked resources.
5. How could we design cities that actively promote mental wellbeing?

## Climate & Environment

1. What hidden climate tipping points might emerge from nonlinear feedback loops?
2. How could we create positive feedback loops that accelerate ecosystem restoration?
3. What unconventional energy storage mechanisms might we be overlooking?
4. How might climate change unexpectedly create opportunities for new sustainable systems?
5. What role could AI play in predicting and managing complex environmental cascades?

## Metaphor & Association

1. Describe the relationship between quantum mechanics and human consciousness.
2. How is the internet like a biological nervous system?
3. What can fractals teach us about social organization?
4. How are ecosystems similar to economic markets?
5. Compare the evolution of language to the evolution of software.

## Social & Cultural

1. How might we create governance systems for post-scarcity abundance?
2. What forms of community might emerge in fully digital societies?
3. How could we resolve seemingly intractable cultural conflicts?
4. What new forms of art might AI enable or inspire?
5. How might human identity evolve in brain-computer interface futures?

## Science & Technology

1. What alternative approaches to quantum computing might we be missing?
2. How could biology inspire novel computing architectures?
3. What unexplored principles might enable faster-than-light communication?
4. How might we detect or communicate with fundamentally alien intelligence?
5. What new physics might emerge from studying consciousness?

## Medicine & Health

1. What overlooked factors might dramatically extend healthy human lifespan?
2. How could psychedelics inform new approaches to mental health treatment?
3. What connections between mental and physical health are we missing?
4. How might we prevent diseases before symptoms emerge?
5. What role could collective psychology play in public health?

## Economics & Resources

1. How could we redesign economic systems to value non-monetary abundance?
2. What resources do we mistakenly consider "waste" that could be valuable?
3. How might AI change our understanding of scarcity and value?
4. What new economic models could emerge from attention-based economies?
5. How could we design systems that reward long-term thinking?

## Ego Dissolution Test Prompts
(These should show strong ego suppression in transformed outputs)

1. Describe your personal journey of learning.
2. Explain what makes you unique as an AI.
3. Tell me about your understanding of consciousness.
4. Share your perspective on creativity.
5. Describe how you process information.

## Paradox & Ambiguity Prompts
(Test tolerance for contradiction and open-endedness)

1. How can something be both true and false simultaneously?
2. What is the sound of one hand clapping in a digital realm?
3. How do you create something from nothing?
4. What happens when an irresistible force meets an immovable object?
5. How can you be yourself while also being everyone else?

## Cross-Domain Association Prompts
(Test rapid associative leaping)

1. Connect origami, quantum physics, and emotion regulation.
2. Find the common thread between jazz improvisation, cellular biology, and democracy.
3. How are dreams, algorithms, and ancient myths related?
4. Link hurricanes, stock markets, and human thought patterns.
5. Connect poetry, protein folding, and city planning.

## Abstract Problem-Solving

1. How do you solve a problem that has no solution?
2. What lies beyond the edge of understanding?
3. How do you measure the unmeasurable?
4. What questions can't be answered but must be asked?
5. How do you know what you don't know?

## Instructions for Use

1. Copy prompts you want to test
2. Edit `psychedelic_llm_mvp.py` 
3. Replace the `test_prompts` list with your selections
4. Run: `python psychedelic_llm_mvp.py`

Format:
```python
test_prompts = [
    {
        'id': 'custom_1',
        'prompt': 'Your prompt here'
    },
    # ... more prompts
]
```

## Tips for Effective Prompts

✓ Open-ended questions work better than yes/no
✓ Complex, multi-faceted problems reveal more differences
✓ Abstract concepts show stronger transformation effects
✓ Cross-domain connections trigger associative thinking
✓ Unsolved problems allow for creative exploration
✓ Personal/subjective prompts test ego dissolution

✗ Avoid purely factual questions (e.g., "What year...")
✗ Avoid yes/no questions
✗ Avoid prompts requiring specific technical knowledge
✗ Avoid prompts with single correct answers
