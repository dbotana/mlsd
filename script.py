
import pandas as pd
import json
from datetime import datetime

# Create comprehensive annotated bibliography
papers_data = {
    'Type': [],
    'Title': [],
    'Authors': [],
    'Year': [],
    'URL': [],
    'Key_Mechanism': [],
    'Bio_Plausibility': [],
    'Implementation_Complexity': [],
    'Code_URL': [],
    'Relevance_Score': [],
    'Notes': []
}

# Add key papers from research
papers = [
    {
        'Type': 'Paper',
        'Title': 'Simulation of Non-Ordinary Consciousness',
        'Authors': 'Khalid M. Saqr',
        'Year': 2025,
        'URL': 'https://arxiv.org/abs/2503.23245',
        'Key_Mechanism': 'Recursive reentry, metaphoric modulation, entropy-scaled destabilization in LLMs',
        'Bio_Plausibility': 'High',
        'Implementation_Complexity': 'Low',
        'Code_URL': 'https://github.com/KNOWDYN/glyph',
        'Relevance_Score': 'High',
        'Notes': 'Complete implementation of psychedelic symbolic cognition in GPT-4o via prompt engineering. Demonstrates ego dissolution, metaphor saturation, semantic destabilization.'
    },
    {
        'Type': 'Paper',
        'Title': 'A whole-brain model of the neural entropy increase elicited by psychedelic drugs',
        'Authors': 'Herzog et al.',
        'Year': 2023,
        'URL': 'https://www.nature.com/articles/s41598-023-32649-7',
        'Key_Mechanism': '5-HT2A receptor gain modulation in dynamic mean-field model',
        'Bio_Plausibility': 'High',
        'Implementation_Complexity': 'High',
        'Code_URL': 'Yes - contact authors',
        'Relevance_Score': 'High',
        'Notes': 'Biophysically grounded whole-brain simulation showing entropy increases under LSD. Uses receptor density maps and structural connectivity. Too complex for single paper but provides biological principles.'
    },
    {
        'Type': 'Paper',
        'Title': 'An Entropy Modulation Theory of Creative Exploration',
        'Authors': 'Hills & Kenett',
        'Year': 2025,
        'URL': 'https://warwick.ac.uk/fac/sci/psych/people/thills/thills/2025hillskenettpsychrev.pdf',
        'Key_Mechanism': 'Executive control of entropy during creative cognition',
        'Bio_Plausibility': 'High',
        'Implementation_Complexity': 'Medium',
        'Code_URL': 'No',
        'Relevance_Score': 'High',
        'Notes': 'Theoretical framework linking entropy modulation to creativity. Proposes formal computational account of how individuals differ in creative products.'
    },
    {
        'Type': 'Thesis',
        'Title': 'Modelling Creativity Using Artificial Neural Networks',
        'Authors': 'Anonymous (University of Tartu)',
        'Year': 2024,
        'URL': 'https://dspace.ut.ee/bitstreams/3e5e9ca3-f212-45f2-90ed-020510d97869/download',
        'Key_Mechanism': 'Entropy modulation via standard deviation tuning in C-GFN',
        'Bio_Plausibility': 'High',
        'Implementation_Complexity': 'Medium',
        'Code_URL': 'No (thesis)',
        'Relevance_Score': 'High',
        'Notes': 'Empirical validation of entropy modulation hypothesis using Continuous Generative Flow Networks. Shows higher entropy leads to faster-and-further phenomenon in creativity.'
    },
    {
        'Type': 'Paper',
        'Title': 'Hierarchical Reasoning Model',
        'Authors': 'Wang et al.',
        'Year': 2025,
        'URL': 'https://arxiv.org/abs/2506.21734',
        'Key_Mechanism': 'Hierarchical recurrent architecture with slow/fast modules',
        'Bio_Plausibility': 'High',
        'Implementation_Complexity': 'High',
        'Code_URL': 'https://github.com/sapientinc/HRM',
        'Relevance_Score': 'Medium',
        'Notes': 'Brain-inspired hierarchical processing at different timescales. 27M parameters achieves strong reasoning. Not psychedelic-specific but relevant for hierarchical flattening concepts.'
    },
    {
        'Type': 'Paper',
        'Title': 'Neural network models for DMT-induced visual hallucinations',
        'Authors': 'Schartner et al.',
        'Year': 2020,
        'URL': 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7734438/',
        'Key_Mechanism': 'StyleGAN and DeepDream for hallucination generation',
        'Bio_Plausibility': 'Medium',
        'Implementation_Complexity': 'Low',
        'Code_URL': 'https://github.com/gordicaleksa/pytorch-deepdream',
        'Relevance_Score': 'High',
        'Notes': 'Uses noise perturbation in generative models to simulate DMT hallucinations. Shows sensory gating mechanisms. Applicable to visual but not linguistic reasoning.'
    },
    {
        'Type': 'Paper',
        'Title': 'Modelling phenomenological differences in aetiologically distinct visual hallucinations using deep neural networks',
        'Authors': 'Suzuki et al.',
        'Year': 2023,
        'URL': 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10791985/',
        'Key_Mechanism': 'Activation maximization with/without natural image prior',
        'Bio_Plausibility': 'High',
        'Implementation_Complexity': 'Medium',
        'Code_URL': 'No',
        'Relevance_Score': 'High',
        'Notes': 'Distinguishes psychedelic vs. neurodegenerative hallucinations via complexity, veridicality, spontaneity dimensions. Framework applicable to symbolic/linguistic hallucinations.'
    },
    {
        'Type': 'Paper',
        'Title': 'LSD flattens the hierarchy of directed information flow in brain networks',
        'Authors': 'Shinozuka et al.',
        'Year': 2025,
        'URL': 'https://direct.mit.edu/imag/article/doi/10.1162/imag_a_00420/125605/',
        'Key_Mechanism': 'Hierarchical flattening of sender/receiver asymmetry',
        'Bio_Plausibility': 'High',
        'Implementation_Complexity': 'Medium',
        'Code_URL': 'No',
        'Relevance_Score': 'High',
        'Notes': 'Demonstrates LSD reduces directional information flow hierarchies. Directly applicable to transformer attention hierarchy flattening.'
    },
    {
        'Type': 'Paper',
        'Title': 'Reduced Precision Underwrites Ego Dissolution and Breakthrough Experiences',
        'Authors': 'Stoliker & Egan',
        'Year': 2022,
        'URL': 'https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2022.827400/full',
        'Key_Mechanism': 'Reduced precision of predictions in hierarchical inference',
        'Bio_Plausibility': 'High',
        'Implementation_Complexity': 'Medium',
        'Code_URL': 'No',
        'Relevance_Score': 'High',
        'Notes': 'Predictive processing account linking reduced precision-weighting to ego dissolution. Applicable to attention temperature/confidence modulation in LLMs.'
    },
    {
        'Type': 'Paper',
        'Title': 'PsychRNN: An Accessible and Flexible Python Package for Training RNNs on Cognitive Tasks',
        'Authors': 'Various',
        'Year': 2020,
        'URL': 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7814477/',
        'Key_Mechanism': 'Biologically-constrained RNN framework',
        'Bio_Plausibility': 'High',
        'Implementation_Complexity': 'Medium',
        'Code_URL': 'Yes - see PMC article',
        'Relevance_Score': 'Medium',
        'Notes': 'Framework for training RNNs with neurobiological constraints. Could be adapted for psychedelic-inspired dynamics.'
    },
    {
        'Type': 'Paper',
        'Title': 'Psilocybin desynchronizes brain networks',
        'Authors': 'Siegel et al.',
        'Year': 2023,
        'URL': 'https://www.nature.com/articles/s41586-024-07624-5',
        'Key_Mechanism': 'Network desynchronization and increased spatial entropy',
        'Bio_Plausibility': 'High',
        'Implementation_Complexity': 'High',
        'Code_URL': 'No',
        'Relevance_Score': 'High',
        'Notes': 'Precision fMRI showing psilocybin disrupts network segregation. Normalized Global Spatial Complexity (NGSC) as entropy measure. Relevant for attention desynchronization.'
    },
    {
        'Type': 'Paper',
        'Title': 'Entropy-Lens: The Information Signature of Transformer Computations',
        'Authors': 'Ali et al.',
        'Year': 2025,
        'URL': 'https://arxiv.org/html/2502.16570v1',
        'Key_Mechanism': 'Shannon entropy tracking through transformer layers',
        'Bio_Plausibility': 'Medium',
        'Implementation_Complexity': 'Low',
        'Code_URL': 'Not specified',
        'Relevance_Score': 'High',
        'Notes': 'Framework for quantifying entropy evolution in transformers. Model-agnostic, works with frozen models. Could track psychedelic-style entropy modulation.'
    },
    {
        'Type': 'Paper',
        'Title': 'MERMAID: Metaphor Generation with Symbolism and Discriminative Decoding',
        'Authors': 'Chakrabarty et al.',
        'Year': 2021,
        'URL': 'https://aclanthology.org/2021.naacl-main.336.pdf',
        'Key_Mechanism': 'Metaphor discriminator guiding seq2seq generation',
        'Bio_Plausibility': 'Low',
        'Implementation_Complexity': 'Medium',
        'Code_URL': 'Not found',
        'Relevance_Score': 'Medium',
        'Notes': 'Generates metaphors via guided decoding. Relevant for psychedelic metaphor proliferation but lacks biological grounding.'
    },
    {
        'Type': 'Paper',
        'Title': 'BioinspiredLLM: Conversational LLM for Bio-inspired Materials',
        'Authors': 'Luu et al.',
        'Year': 2023,
        'URL': 'https://onlinelibrary.wiley.com/doi/10.1002/advs.202306724',
        'Key_Mechanism': 'Domain-specific LLM fine-tuning with RAG',
        'Bio_Plausibility': 'Low',
        'Implementation_Complexity': 'Medium',
        'Code_URL': 'https://huggingface.co/lamm-mit/BioinspiredLLM',
        'Relevance_Score': 'Low',
        'Notes': 'Example of biologically-inspired LLM application. Not psychedelic-related but shows fine-tuning methodology.'
    },
    {
        'Type': 'Paper',
        'Title': 'Epistemic Destabilization: AI-Driven Knowledge Generation',
        'Authors': 'Various',
        'Year': 2025,
        'URL': 'https://ojs.aaai.org/index.php/AIES/article/view/36724',
        'Key_Mechanism': 'Recursive drift and symbolic convergence in LLMs',
        'Bio_Plausibility': 'Low',
        'Implementation_Complexity': 'Low',
        'Code_URL': 'No',
        'Relevance_Score': 'Medium',
        'Notes': 'Analyzes how LLMs can experience semantic drift under recursive generation. Conceptually related to psychedelic symbolic destabilization.'
    },
]

for paper in papers:
    for key in papers_data.keys():
        papers_data[key].append(paper.get(key, 'N/A'))

papers_df = pd.DataFrame(papers_data)
papers_df.to_csv('psychedelic_llm_papers.csv', index=False)

print("Created psychedelic_llm_papers.csv")
print(f"Total papers: {len(papers_df)}")
print("\nFirst 3 entries:")
print(papers_df[['Title', 'Authors', 'Year', 'Relevance_Score']].head(3))
