# 🧠 Psychedelic LLM MVP - Complete Package

## Quick Start (< 5 minutes)

```bash
# 1. Extract files to a directory
cd psychedelic_llm_mvp/

# 2. Run setup
bash setup.sh

# 3. Set your API key
export ANTHROPIC_API_KEY='your-anthropic-key-here'

# 4. Run quick test
python quick_example.py

# 5. Run full experiment
python psychedelic_llm_mvp.py

# 6. Analyze results
python analyze_results.py
```

## What You Have

### Core Files

1. **psychedelic_llm_mvp.py** (518 lines)
   - Main implementation with all operators
   - PsychedelicLLM class with 6 transformation modes
   - MetricsEvaluator for psychedelic phenomenology metrics
   - ExperimentRunner for automated testing
   - Complete pipeline from prompt to CSV export

2. **quick_example.py** (77 lines)
   - Simple test of single prompt
   - Baseline vs transformed comparison
   - Perfect for rapid iteration

3. **analyze_results.py** (267 lines)
   - Statistical analysis of CSV results
   - Comparison to baseline
   - Recommendations engine
   - Export comparison tables

### Documentation

4. **README.md** (comprehensive)
   - Complete usage guide
   - Operator descriptions
   - Metrics explained
   - Cost estimation
   - Troubleshooting
   - Biological grounding
   - Citation info

5. **custom_prompts.md**
   - 50+ ready-to-use prompts
   - Organized by category
   - Tips for effective prompts
   - Usage instructions

### Configuration

6. **config.ini**
   - Adjustable parameters
   - Model selection
   - Operator toggles
   - Threshold settings

7. **requirements.txt**
   - Single dependency: anthropic

8. **setup.sh**
   - Automated setup script
   - Dependency installation
   - Environment checks

## File Structure

```
psychedelic_llm_mvp/
├── psychedelic_llm_mvp.py    # Main implementation
├── quick_example.py           # Quick test script
├── analyze_results.py         # Results analyzer
├── README.md                  # Full documentation
├── custom_prompts.md          # Prompt templates
├── config.ini                 # Configuration
├── requirements.txt           # Dependencies
├── setup.sh                   # Setup script
└── (generated files)
    ├── psychedelic_llm_results.csv      # Experiment results
    └── operator_comparison.csv          # Statistical comparison
```

## Implementation Highlights

### 6 Transformation Operators

1. **Baseline** - Standard LLM response (control)
2. **Recursive Reentry** - Self-referential symbolic loops
3. **Metaphoric Modulation** - Cross-domain associative proliferation
4. **Entropy Destabilization** - High-temperature stochastic sampling
5. **Ego Dissolution** - First-person suppression, collective framing
6. **Rapid Association** - LSD-like associative leaping
7. **Full Transform** - Sequential pipeline of all operators

### 5 Psychedelic Metrics

1. **First Person Count** - Ego dissolution measure
2. **Lexical Diversity** - Semantic exploration (type-token ratio)
3. **Metaphor Density** - Associative richness (metaphors/sentence)
4. **Sentence Complexity** - Mean words per sentence
5. **Word Count** - Verbosity/elaboration

### Evaluation Pipeline

```
Prompt → Operator(s) → Output → Metrics → CSV → Analysis → Recommendations
```

## Scientific Basis

Based on peer-reviewed psychedelic neuroscience:

- **Saqr 2025** - Glyph framework (symbolic operators)
- **Herzog et al. 2023** - Entropy increase mechanisms
- **Shinozuka et al. 2025** - Hierarchical flattening
- **Stoliker & Egan 2022** - Reduced precision & ego dissolution
- **Carhart-Harris 2016** - Neural correlates of psychedelic states

## Expected Results

### Baseline LLM
- Linear, logical reasoning
- Step-by-step problem solving
- Moderate first-person usage
- Lower metaphor density
- High coherence

### Psychedelic-Transformed LLM
- Rapid associative leaping
- Cross-domain connections
- Reduced first-person pronouns (ego dissolution)
- Higher metaphor density
- Tolerance for ambiguity/paradox
- Potential coherence reduction (flag with coherent=False)

## Use Cases

### Research Applications
- Creativity enhancement studies
- Problem-solving augmentation
- Metaphorical reasoning exploration
- Cognitive flexibility modeling
- Psychedelic phenomenology simulation

### Practical Applications
- Brainstorming assistance
- Creative writing tools
- Novel problem-solving
- Cross-disciplinary thinking
- Conceptual exploration

## Performance

### Speed
- ~5-10 seconds per operator per prompt
- ~30-60 seconds for full comparison (6 operators)
- ~5 minutes for complete experiment (5 prompts × 6 operators)

### Cost (Claude API, Oct 2025 pricing)
- Per prompt (all operators): ~$0.05-0.15
- Full experiment (5 prompts): ~$0.25-0.75
- 100 prompts: ~$5-15

### Resource Requirements
- No GPU needed (API-based)
- Minimal RAM (~100MB)
- No training required
- Works on any machine with Python 3.8+

## Validation Approach

### Quantitative
1. Compare metric distributions (baseline vs transformed)
2. Statistical significance testing (t-tests, effect sizes)
3. Check for expected patterns:
   - ↓ First-person count (ego dissolution)
   - ↑ Metaphor density (associative richness)
   - ↑ Lexical diversity (semantic exploration)

### Qualitative
1. Human evaluation of creativity
2. Expert rating of "psychedelic-like" quality
3. Phenomenological alignment with trip reports
4. Usefulness for solving real problems
5. Novel insights generated

## Next Steps

### Week 1: Initial Testing
- Run on 10-20 diverse prompts
- Review outputs qualitatively
- Identify best-performing operators
- Adjust parameters in config.ini

### Week 2: Validation
- A/B test with blind raters
- Collect creativity ratings
- Compare to baseline on benchmarks
- Document failure modes

### Week 3: Optimization
- Iterate on operator parameters
- Test operator combinations
- Refine prompts for specific use cases
- Improve coherence checking

### Week 4: Application
- Apply to your research domain
- Test on real unsolved problems
- Evaluate practical utility
- Prepare publication materials

## Extending the MVP

### Easy Extensions
- Add GPT or Llama API support
- Implement additional metrics
- Create web interface
- Add visualization tools
- Build human evaluation system

### Research Extensions
- Fine-tuning experiments
- Semantic embedding analysis
- Cross-model comparisons
- Longitudinal studies
- Clinical applications

## Support & Citation

### Get Help
- Read README.md for detailed docs
- Check custom_prompts.md for prompt ideas
- Review config.ini for parameter tuning
- Run analyze_results.py for insights

### Citation
If you use this in research, cite:

```bibtex
@software{psychedelic_llm_mvp,
  title={Psychedelic-Inspired LLM MVP},
  author={Based on Saqr 2025, Herzog et al. 2023, and others},
  year={2025},
  note={Implementation of symbolic transformation operators}
}
```

## License

MIT License - Free to use, modify, and extend for research.

---

**Built with**: Anthropic Claude API, Python 3, Psychedelic Neuroscience

**Goal**: Enable researchers to test whether psychedelic-inspired cognitive mechanisms can enhance LLM creativity, flexibility, and problem-solving on complex, open-ended challenges.

**Status**: Production-ready MVP for immediate testing and iteration.

🧪 Ready to explore novel reasoning patterns!
