# Psychedelic-Inspired LLM MVP

A minimum viable product for testing how psychedelic-inspired cognitive mechanisms can modify language model reasoning and problem-solving, **optimized for generating creative solutions to unsolved problems**.

## Overview

This MVP implements symbolic transformation operators based on psychedelic neuroscience research (Saqr 2025, Herzog et al. 2023, Stoliker & Egan 2022) to simulate LSD-like reasoning patterns in LLMs.

### Implemented Operators

**Core Operators:**
1. **Recursive Reentry** - Self-referential symbolic loops with optional problem-grounding
2. **Metaphoric Modulation** - Proliferation of metaphorical mappings across distant semantic domains
3. **Entropy Destabilization** - Increased sampling diversity through higher temperature parameters
4. **Ego Dissolution** - Suppression of first-person agency, collective/process-oriented framing
5. **Rapid Association Mode** - Cross-domain associative leaping mimicking LSD cognition

**Problem-Solving Operators (NEW):**
6. **Creative Synthesis** - 5-strategy reframing (cross-domain, constraints-as-resources, inversion, scale-shift, metaphoric bridges)
7. **Problem-Focused Transform** - Optimized pipeline: creative synthesis → light ego dissolution (balances creativity with coherence)

**Legacy:**
8. **Full Transform** - Sequential pipeline applying all operators (⚠️ can lose problem context)

### Key Features

- ✅ Comparative analysis: baseline vs. transformed outputs
- ✅ Quantitative metrics from psychedelic phenomenology literature
- ✅ CSV/JSON export with timestamped organization
- ✅ Coherence checking to flag destabilized outputs
- ✅ **Problem-focused operators that maintain relevance while boosting creativity**
- ✅ Test suite with 8 real unsolved problems (consciousness, dark matter, aging, P vs NP, etc.)
- ✅ Low resource cost (API-based, no training required)

## Installation

### Prerequisites

- Python 3.8+
- Anthropic API key ([get one here](https://console.anthropic.com/))

### Setup

```bash
# Clone or download this repository
cd psychedelic_llm_mvp/

# Install dependencies
pip install anthropic python-dotenv

# Set your API key in .env file
echo "ANTHROPIC_API_KEY=your-key-here" > .env
```

## Usage

### Quick Test: Problem-Focused Transform

Test the new problem-focused operator on a single hard problem:

```bash
python test_problem_focused.py
```

This demonstrates creative_synthesis + light ego dissolution on an AI alignment challenge.

### Full Experiment: Unsolved Problems

Run the complete MVP with 8 unsolved problems across domains:

```bash
python psychedelic_llm_mvp.py
```

This will:
1. Test 8 hard problems (consciousness, dark matter, aging, P vs NP, climate, alignment, fusion, memory)
2. Apply problem-focused operators (baseline, problem_focused, creative_synthesis, rapid_association)
3. Calculate psychedelic phenomenology metrics
4. Save results to `psychedelic_llm_results.csv`
5. Print recommendations for creative problem-solving

### Interactive Demo

Run the original quick example (consciousness question):

```bash
python quick_example.py
```

Saves timestamped JSON/CSV to `results/YYYY-MM-DD/HH-MM-SS/`

### Custom Experiments

```python
from psychedelic_llm_mvp import PsychedelicLLM, MetricsEvaluator, ExperimentRunner
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('ANTHROPIC_API_KEY')

# Initialize
runner = ExperimentRunner(api_key)

# Run single comparison with NEW operators
result = runner.run_comparison(
    prompt="How can we reverse cellular aging without triggering cancer?",
    prompt_id="aging_challenge",
    operators=['baseline', 'problem_focused', 'creative_synthesis']
)

# Save results
runner.save_results('my_results.csv')
runner.print_summary()
```
result = runner.run_comparison(
    prompt="How might consciousness emerge from computation?",
    prompt_id="test_1",
    operators=['baseline', 'full_transform', 'rapid_association']
)

# Save results
runner.save_results('my_results.csv')
runner.print_summary()
```

### Individual Operators

```python
from psychedelic_llm_mvp import PsychedelicLLM

llm = PsychedelicLLM(api_key='your-api-key')

# Try individual operators
prompt = "Explain quantum entanglement"

baseline = llm.baseline_response(prompt)
recursive = llm.recursive_reentry(prompt, depth=2)
metaphor = llm.metaphoric_modulation(prompt)
ego_dissolved = llm.ego_dissolution(prompt)
rapid = llm.rapid_association_mode(prompt)
full = llm.full_psychedelic_transform(prompt)
```

## Metrics Explained

The system calculates five key metrics aligned with psychedelic phenomenology research:

| Metric | Description | Higher = | Lower = |
|--------|-------------|----------|---------|
| **First Person Count** | Number of I/me/my/mine pronouns | More egocentric | More ego-dissolved |
| **Lexical Diversity** | Type-token ratio | More semantic exploration | More repetitive |
| **Metaphor Density** | Metaphorical expressions per sentence | More associative richness | More literal |
| **Sentence Complexity** | Mean words per sentence | More elaborate | More concise |
| **Word Count** | Total words generated | More verbose | More concise |

### Expected Patterns

**Baseline LLM:**
- Moderate first-person usage
- Logical, stepwise structure
- Lower metaphor density
- High coherence

**Psychedelic-Transformed LLM:**
- Reduced first-person (ego dissolution)
- Higher metaphor density
- Increased lexical diversity
- Rapid associative leaping
- Tolerance for ambiguity/paradox
- Some outputs may have reduced coherence

## Output Format

Results are saved to CSV with these columns:

- `timestamp` - When the run occurred
- `prompt_id` - Identifier for the prompt
- `prompt` - The original prompt text
- `operator` - Which operator was applied
- `output_text` - Generated response
- `coherent` - Boolean flag for coherence
- `metric_*` - All calculated metrics

## Interpreting Results

### Successful Psychedelic Transformation

✓ Reduced first-person count (ego dissolution working)
✓ Increased metaphor density (metaphoric thinking active)
✓ Higher lexical diversity (semantic exploration)
✓ Maintains coherence (not destabilized)
✓ Shows associative leaping across domains

### Over-Destabilization Warning Signs

⚠ Coherence = False
⚠ Excessive repetition
⚠ Loss of relevance to prompt
⚠ Fragmented or nonsensical output

**Solution**: Reduce entropy_scale parameter or skip entropy operator

## Customization

### Adjust Operator Parameters

Edit `psychedelic_llm_mvp.py`:

```python
# Recursive depth (default: 2)
recursive_reentry(prompt, depth=3)

# Entropy scale (default: 1.5)
entropy_destabilization(prompt, entropy_scale=2.0)

# Temperature in baseline (default: 0.7)
baseline_response(prompt)  # Change in function
```

### Add Custom Prompts

```python
test_prompts = [
    {
        'id': 'my_problem_1',
        'prompt': 'Your custom prompt here...'
    },
    # ... more prompts
]
```

### Change LLM Model

```python
llm = PsychedelicLLM(
    api_key='your-key',
    model='claude-opus-4'  # or claude-sonnet-4, etc.
)
```

## Cost Estimation

Based on Claude API pricing (as of Oct 2025):

- **Per prompt**: ~6 API calls (1 baseline + 5 operators)
- **Tokens per call**: ~500-1500 (depends on complexity)
- **Total per prompt**: ~$0.05-0.15
- **Full experiment (5 prompts)**: ~$0.25-0.75

**Budget-friendly tips:**
1. Start with 2-3 prompts
2. Test individual operators first
3. Use shorter prompts initially
4. Set max_tokens=500 for faster iteration

## Validation Strategy

### Quantitative Assessment

1. Compare metric distributions between baseline and transformed
2. Check for statistical significance (t-tests)
3. Look for expected patterns (lower ego, higher metaphor)

### Qualitative Assessment

1. Human evaluation of "psychedelic-like" quality
2. Creativity expert ratings
3. Phenomenological alignment with trip reports
4. Usefulness for solving novel problems

### Recommended Next Steps

1. **Week 1**: Run MVP on 10-20 diverse prompts
2. **Week 2**: A/B test with human evaluators
3. **Week 3**: Iterate on operator parameters
4. **Week 4**: Test on domain-specific problems (your research area)

## Biological Grounding

This implementation is based on established psychedelic neuroscience principles:

### 1. Entropy Increase (Herzog et al. 2023)
→ Higher temperature sampling, diversity metrics

### 2. Hierarchical Flattening (Shinozuka et al. 2025)
→ Mixing abstract/concrete freely, lateral exploration

### 3. Reduced Precision (Stoliker & Egan 2022)
→ Lower confidence predictions via stochastic sampling

### 4. Ego Dissolution (Carhart-Harris et al. 2016)
→ Suppression of first-person language, collective framing

### 5. Metaphoric Thinking (Saqr 2025)
→ Cross-domain association proliferation

## Troubleshooting

**Issue**: API rate limits
- **Solution**: Add time.sleep(1) between calls

**Issue**: Incoherent outputs
- **Solution**: Reduce entropy_scale or skip full_transform

**Issue**: Low metaphor density in transformed output
- **Solution**: Adjust metaphor_prompt or try rapid_association mode

**Issue**: Still seeing high first-person counts
- **Solution**: Strengthen ego_dissolution prompt or apply twice

## Citation

If you use this code in research, please cite the foundational papers:

```bibtex
@article{saqr2025glyph,
  title={Simulation of Non-Ordinary Consciousness},
  author={Saqr, Khalid M.},
  journal={arXiv preprint arXiv:2503.23245},
  year={2025}
}

@article{herzog2023entropy,
  title={A whole-brain model of the neural entropy increase elicited by psychedelic drugs},
  author={Herzog, R. and others},
  journal={Scientific Reports},
  volume={13},
  year={2023}
}
```

## License

MIT License - feel free to modify and extend for your research.

## Contact & Contributions

This is a research MVP - contributions and improvements welcome!

Key areas for extension:
- Additional metrics (semantic curvature, embedding distances)
- More sophisticated coherence checking
- Alternative LLM APIs (GPT, Llama)
- Fine-tuning experiments
- Human evaluation interface

---

**Research Goal**: Test whether psychedelic-inspired cognitive mechanisms can enhance LLM creativity, flexibility, and problem-solving on complex, open-ended challenges.

**Expected Outcome**: Identification of operator combinations that produce novel, creative, and "psychedelic-like" reasoning patterns while maintaining sufficient coherence for practical applications.
