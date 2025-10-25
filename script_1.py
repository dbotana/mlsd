
# Create Code Repository Matrix as Markdown
code_repos_md = """# Code Repository Matrix for Psychedelic-Inspired LLM Modifications

| Repository | Language | Framework | Key Features | Paper Link | Docs Quality | Adaptability to LLMs |
|------------|----------|-----------|--------------|------------|--------------|---------------------|
| **KNOWDYN/glyph** | Python | GPT-4o API | Recursive reentry, metaphoric modulation, entropy-scaled destabilization operators; symbolic transformation interface | [Saqr 2025](https://arxiv.org/abs/2503.23245) | Good | **High** - Direct symbolic manipulation via prompting |
| **gordicaleksa/pytorch-deepdream** | Python | PyTorch | Activation maximization for hallucination generation; gradient ascent on intermediate layers | [DeepDream](https://github.com/gordicaleksa/pytorch-deepdream) | Excellent | Medium - Visual-focused but principles transferable |
| **sapientinc/HRM** | Python | PyTorch | Hierarchical recurrent modules (slow/fast); brain-inspired temporal separation | [Wang et al. 2025](https://arxiv.org/abs/2506.21734) | Excellent | Medium - Demonstrates hierarchical processing |
| **lamm-mit/BioinspiredLLM** | Python | Transformers | Fine-tuned Llama-2 for bio-inspired materials; RAG integration | [Luu et al. 2023](https://onlinelibrary.wiley.com/doi/10.1002/advs.202306724) | Excellent | Low - Domain-specific but shows fine-tuning approach |
| **PsychRNN** | Python | NumPy/PyTorch | Biologically-constrained RNN training framework | [PMC7814477](https://pmc.ncbi.nlm.nih.gov/articles/PMC7814477/) | Good | Medium - RNN-based cognitive modeling |
| **Entropy-Lens** (concept) | Python | PyTorch/TF | Shannon entropy tracking through transformer layers; model-agnostic | [Ali et al. 2025](https://arxiv.org/html/2502.16570v1) | Good (paper only) | **High** - Direct applicability to LLM analysis |
| **C-GFN implementations** | Python | PyTorch | Continuous Generative Flow Networks with entropy modulation | [Thesis](https://dspace.ut.ee/bitstreams/3e5e9ca3-f212-45f2-90ed-020510d97869/download) | Fair (thesis) | Medium - Demonstrates entropy-creativity link |

## Additional Relevant Repositories

### Whole-Brain Models (Too Complex for Direct Use)
- **DMF entropy models** - Dynamic mean-field simulations of LSD effects ([Herzog et al. 2023](https://www.nature.com/articles/s41598-023-32649-7))
  - Language: Python (MATLAB/NumPy)
  - Framework: Custom ODE solvers
  - **Not recommended** for LLM projects due to complexity

### Metaphor Generation
- **MERMAID** - Metaphor generation with symbolism ([Chakrabarty et al. 2021](https://aclanthology.org/2021.naacl-main.336.pdf))
  - Language: Python
  - Framework: Hugging Face Transformers
  - Adaptability: Medium - Shows metaphor proliferation technique

### General NLP/Transformer Tools
- **Hugging Face Transformers** - Essential for any LLM modification work
- **vLLM** - Efficient inference platform for experimentation
- **LlamaIndex** - RAG framework (used in BioinspiredLLM)

## Priority Recommendations for PhD Research

1. **Start Here:** `KNOWDYN/glyph` - Smallest codebase, highest relevance, immediate applicability
2. **Conceptual Framework:** Entropy-Lens paper - Provides measurement methodology
3. **Biological Grounding:** Herzog et al. 2023 + Stoliker & Egan 2022 - Extract principles without full implementation
4. **Metaphor Module:** MERMAID approach - Can be integrated as sub-component

## Installation Complexity Rankings
- **Low:** glyph (API-based), Entropy-Lens (inference-only)
- **Medium:** DeepDream, MERMAID, PsychRNN
- **High:** HRM, whole-brain DMF models
"""

with open('psychedelic_llm_code.md', 'w') as f:
    f.write(code_repos_md)

print("Created psychedelic_llm_code.md")
print("Repository matrix includes 7 main repositories with priority rankings")
