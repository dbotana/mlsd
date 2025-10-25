#!/usr/bin/env python3
"""
Psychedelic-Inspired LLM MVP
Implements symbolic transformation operators to modify LLM reasoning patterns.
Based on: Saqr 2025 (Glyph framework) and psychedelic neuroscience literature.
"""

import anthropic
import json
import csv
from datetime import datetime
from typing import Dict, List, Tuple, Optional
import re
from collections import Counter
import os
from dotenv import load_dotenv

class PsychedelicLLM:
    """
    Implements psychedelic-inspired symbolic transformation operators.
    
    Operators:
    1. Recursive Reentry - Self-referential symbolic loops
    2. Metaphoric Modulation - Proliferation of metaphorical mappings
    3. Entropy Destabilization - Increased sampling diversity
    4. Ego Dissolution - Suppression of first-person agency
    """
    
    def __init__(self, api_key: str, model: str = "claude-sonnet-4-5-20250929"):
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = model
        self.results = []
        
    def baseline_response(self, prompt: str) -> str:
        """Generate baseline response without transformations."""
        message = self.client.messages.create(
            model=self.model,
            max_tokens=1000,
            temperature=0.7,
            messages=[{"role": "user", "content": prompt}]
        )
        return message.content[0].text
    
    def recursive_reentry(self, prompt: str, depth: int = 2, preserve_problem: bool = True) -> str:
        """
        Apply recursive self-reference operator.
        Feeds output back as input with meta-cognitive prompting.
        If preserve_problem=True, keeps original problem grounded throughout.
        """
        original_prompt = prompt
        current_text = prompt
        
        for i in range(depth):
            if preserve_problem:
                reentry_prompt = f"""Original problem: "{original_prompt}"

Current exploration: "{current_text}"

Deepen this exploration through recursive layers:
- What hidden assumptions or constraints shape this problem?
- What connections to other domains reveal new solution pathways?
- How does questioning the question itself open new possibilities?

Stay grounded in the original problem while expanding the solution space."""
            else:
                reentry_prompt = f"""Consider this statement:
"{current_text}"

Now explore it through recursive symbolic layers:
- Layer {i+1}: What does this reveal about the nature of understanding itself?
- How does this insight fold back into and transform the original statement?
- What new meanings emerge from this self-referential loop?

Provide a response that integrates these meta-cognitive reflections."""

            message = self.client.messages.create(
                model=self.model,
                max_tokens=1000,
                temperature=0.8,
                messages=[{"role": "user", "content": reentry_prompt}]
            )
            current_text = message.content[0].text
            
        return current_text
    
    def metaphoric_modulation(self, prompt: str) -> str:
        """
        Replace literal concepts with metaphoric equivalents.
        Proliferate cross-domain connections.
        """
        metaphor_prompt = f"""Transform this into rich metaphorical language:

"{prompt}"

Instructions:
- Replace concrete concepts with symbolic/metaphoric equivalents
- Draw unexpected connections between distant semantic domains
- Use sensory and emotional imagery
- Proliferate analogies and associations
- Embrace poetic and figurative language

Provide a metaphor-saturated response."""

        message = self.client.messages.create(
            model=self.model,
            max_tokens=1000,
            temperature=0.9,
            messages=[{"role": "user", "content": metaphor_prompt}]
        )
        return message.content[0].text
    
    def entropy_destabilization(self, prompt: str, entropy_scale: float = 1.5) -> str:
        """
        Increase sampling entropy for semantic drift.
        Uses higher temperature parameter for increased diversity.
        """
        # Temperature scaled by entropy_scale
        temp = min(0.7 + (entropy_scale * 0.3), 1.0)
        
        message = self.client.messages.create(
            model=self.model,
            max_tokens=1000,
            temperature=temp,
            messages=[{"role": "user", "content": prompt}]
        )
        return message.content[0].text
    
    def ego_dissolution(self, prompt: str) -> str:
        """
        Suppress first-person agentive language.
        De-center narrative self, use process-oriented framing.
        """
        ego_prompt = f"""Respond to this without using first-person pronouns (I, me, my, mine):

"{prompt}"

Instructions:
- De-center the narrative self
- Use passive constructions or attribute agency to processes
- Frame responses as emergent phenomena rather than personal actions
- Adopt collective, distributed, or impersonal perspectives
- Focus on relationships and interconnections rather than individual agency

Provide an ego-dissolved response."""

        message = self.client.messages.create(
            model=self.model,
            max_tokens=1000,
            temperature=0.8,
            messages=[{"role": "user", "content": ego_prompt}]
        )
        return message.content[0].text
    
    def full_psychedelic_transform(self, prompt: str) -> str:
        """
        Apply complete transformation pipeline.
        Sequential application: reentry → metaphor → entropy → ego dissolution
        """
        # Stage 1: Recursive reentry
        x = self.recursive_reentry(prompt, depth=2)
        
        # Stage 2: Metaphoric modulation
        x = self.metaphoric_modulation(x)
        
        # Stage 3: Entropy destabilization (applied implicitly through high temp)
        x = self.entropy_destabilization(x, entropy_scale=1.5)
        
        # Stage 4: Ego dissolution
        x = self.ego_dissolution(x)
        
        return x
    
    def rapid_association_mode(self, prompt: str) -> str:
        """
        Special mode: Rapid associative thinking with cross-domain connections.
        Mimics LSD's associative leaping.
        """
        rapid_prompt = f"""Respond to this with rapid, divergent associative thinking:

"{prompt}"

Think like a mind on LSD:
- Make unexpected leaps between distant concepts
- Draw connections across multiple domains simultaneously
- Let thoughts branch in many directions at once
- Embrace tangents and surprising juxtapositions
- Mix abstract and concrete freely
- Allow emotional and sensory associations
- Tolerate ambiguity and paradox

Provide a response rich with diverse, rapid associations."""

        message = self.client.messages.create(
            model=self.model,
            max_tokens=1500,
            temperature=0.95,
            messages=[{"role": "user", "content": rapid_prompt}]
        )
        return message.content[0].text
    
    def creative_synthesis(self, prompt: str) -> str:
        """
        New operator: Creative problem-solving synthesis.
        Combines cross-domain thinking with constraint satisfaction.
        Optimized for generating novel solutions to hard problems.
        """
        synthesis_prompt = f"""Approach this problem with creative synthesis:

"{prompt}"

Think like a creative polymath attacking an unsolved problem:

1. REFRAME: What if we viewed this through lenses from biology, physics, art, computation, and philosophy simultaneously?

2. CONSTRAINTS AS RESOURCES: What limitations in this problem could become generative? How might "impossible" constraints force novel solutions?

3. INVERT & RECOMBINE: What happens if we invert assumptions? What adjacent impossibles might combine into a new possible?

4. SCALE SHIFT: How does this problem look at nano-scale? Cosmic scale? Temporal scales from microseconds to millennia?

5. METAPHORIC BRIDGES: What natural systems, historical innovations, or artistic movements solve analogous problems?

Provide 2-3 concrete, unconventional solution pathways. Be specific, surprising, and actionable. Avoid generic advice."""

        message = self.client.messages.create(
            model=self.model,
            max_tokens=1500,
            temperature=0.9,
            messages=[{"role": "user", "content": synthesis_prompt}]
        )
        return message.content[0].text
    
    def problem_focused_transform(self, prompt: str) -> str:
        """
        Optimized transformation for unsolved problems.
        Balances creativity with relevance and actionability.
        Pipeline: creative synthesis → ego dissolution (lighter touch)
        """
        # Stage 1: Creative synthesis (cross-domain + constraints)
        x = self.creative_synthesis(prompt)
        
        # Stage 2: Light ego dissolution (keep collective framing, allow more structure)
        ego_light_prompt = f"""Reframe this solution exploration using collective/impersonal voice:

"{x}"

Transform first-person statements into process-oriented or collective framings, but preserve:
- Technical precision
- Concrete action steps
- Solution coherence

Keep the creative insights while removing individual ego markers."""

        message = self.client.messages.create(
            model=self.model,
            max_tokens=1500,
            temperature=0.7,
            messages=[{"role": "user", "content": ego_light_prompt}]
        )
        
        return message.content[0].text


class MetricsEvaluator:
    """Calculate psychedelic phenomenology metrics."""
    
    @staticmethod
    def count_first_person_pronouns(text: str) -> int:
        """Count first-person pronouns (ego suppression metric)."""
        pronouns = r'\b(I|me|my|mine|myself)\b'
        return len(re.findall(pronouns, text, re.IGNORECASE))
    
    @staticmethod
    def lexical_diversity(text: str) -> float:
        """Calculate type-token ratio (lexical richness)."""
        words = re.findall(r'\b\w+\b', text.lower())
        if not words:
            return 0.0
        return len(set(words)) / len(words)
    
    @staticmethod
    def estimate_metaphor_density(text: str) -> float:
        """
        Estimate metaphor density using heuristics.
        Looks for: "like", "as", figurative language patterns.
        Note: This is a rough approximation.
        """
        metaphor_markers = [
            r'\blike\b', r'\bas\b', r'\bseems to\b', r'\bappears to\b',
            r'\bmirrors?\b', r'\bechoes?\b', r'\breflects?\b', r'\bembod(y|ies)\b',
            r'\bresembles?\b', r'\bsymbolizes?\b', r'\breveal[s]?\b'
        ]
        
        sentences = re.split(r'[.!?]+', text)
        metaphor_count = 0
        
        for marker in metaphor_markers:
            metaphor_count += len(re.findall(marker, text, re.IGNORECASE))
        
        return metaphor_count / max(len(sentences), 1)
    
    @staticmethod
    def sentence_complexity(text: str) -> float:
        """Mean sentence length (tokens)."""
        sentences = [s.strip() for s in re.split(r'[.!?]+', text) if s.strip()]
        if not sentences:
            return 0.0
        
        word_counts = [len(re.findall(r'\b\w+\b', s)) for s in sentences]
        return sum(word_counts) / len(word_counts)
    
    @staticmethod
    def word_count(text: str) -> int:
        """Total word count."""
        return len(re.findall(r'\b\w+\b', text))
    
    @staticmethod
    def evaluate_all(text: str) -> Dict[str, float]:
        """Calculate all metrics."""
        return {
            'first_person_count': MetricsEvaluator.count_first_person_pronouns(text),
            'lexical_diversity': MetricsEvaluator.lexical_diversity(text),
            'metaphor_density': MetricsEvaluator.estimate_metaphor_density(text),
            'sentence_complexity': MetricsEvaluator.sentence_complexity(text),
            'word_count': MetricsEvaluator.word_count(text)
        }


class ExperimentRunner:
    """Orchestrates experiments and logs results."""
    
    def __init__(self, api_key: str):
        self.llm = PsychedelicLLM(api_key)
        self.evaluator = MetricsEvaluator()
        self.results = []
        
    def run_comparison(self, prompt: str, prompt_id: str, 
                      operators: List[str] = ['baseline', 'full_transform']) -> Dict:
        """
        Run baseline vs transformed comparison.
        
        Args:
            prompt: The input prompt
            prompt_id: Identifier for this prompt
            operators: Which operators to apply ['baseline', 'recursive', 'metaphor', 
                       'entropy', 'ego', 'full_transform', 'rapid_association']
        """
        results = {
            'prompt_id': prompt_id,
            'prompt': prompt,
            'timestamp': datetime.now().isoformat(),
            'outputs': {}
        }
        
        for operator in operators:
            print(f"  Running: {operator}...")
            
            try:
                if operator == 'baseline':
                    output = self.llm.baseline_response(prompt)
                elif operator == 'recursive':
                    output = self.llm.recursive_reentry(prompt)
                elif operator == 'recursive_grounded':
                    output = self.llm.recursive_reentry(prompt, preserve_problem=True)
                elif operator == 'metaphor':
                    output = self.llm.metaphoric_modulation(prompt)
                elif operator == 'entropy':
                    output = self.llm.entropy_destabilization(prompt)
                elif operator == 'ego':
                    output = self.llm.ego_dissolution(prompt)
                elif operator == 'full_transform':
                    output = self.llm.full_psychedelic_transform(prompt)
                elif operator == 'rapid_association':
                    output = self.llm.rapid_association_mode(prompt)
                elif operator == 'creative_synthesis':
                    output = self.llm.creative_synthesis(prompt)
                elif operator == 'problem_focused':
                    output = self.llm.problem_focused_transform(prompt)
                else:
                    print(f"  Unknown operator: {operator}, skipping")
                    continue
                
                metrics = self.evaluator.evaluate_all(output)
                
                results['outputs'][operator] = {
                    'text': output,
                    'metrics': metrics,
                    'coherent': self._check_coherence(output)
                }
                
            except Exception as e:
                print(f"  Error with {operator}: {str(e)}")
                results['outputs'][operator] = {
                    'text': f"ERROR: {str(e)}",
                    'metrics': {},
                    'coherent': False
                }
        
        self.results.append(results)
        return results
    
    def _check_coherence(self, text: str) -> bool:
        """
        Basic coherence check.
        Flags incoherent outputs based on simple heuristics.
        """
        # Check for minimum length
        if len(text.strip()) < 50:
            return False
        
        # Check for excessive repetition
        words = re.findall(r'\b\w+\b', text.lower())
        if len(words) > 20:
            word_freq = Counter(words)
            most_common_freq = word_freq.most_common(1)[0][1]
            if most_common_freq > len(words) * 0.3:  # If any word is >30% of text
                return False
        
        return True
    
    def save_results(self, filename: str = 'psychedelic_llm_results.csv'):
        """Save results to CSV file."""
        if not self.results:
            print("No results to save.")
            return
        
        rows = []
        for result in self.results:
            for operator, data in result['outputs'].items():
                row = {
                    'timestamp': result['timestamp'],
                    'prompt_id': result['prompt_id'],
                    'prompt': result['prompt'],
                    'operator': operator,
                    'output_text': data['text'],
                    'coherent': data['coherent'],
                    **{f'metric_{k}': v for k, v in data['metrics'].items()}
                }
                rows.append(row)
        
        fieldnames = ['timestamp', 'prompt_id', 'prompt', 'operator', 'output_text', 
                     'coherent', 'metric_first_person_count', 'metric_lexical_diversity',
                     'metric_metaphor_density', 'metric_sentence_complexity', 
                     'metric_word_count']
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
        
        print(f"\nResults saved to: {filename}")
    
    def print_summary(self):
        """Print summary comparison of operators."""
        if not self.results:
            print("No results to summarize.")
            return
        
        print("\n" + "="*80)
        print("SUMMARY: Operator Comparison")
        print("="*80)
        
        # Aggregate metrics by operator
        operator_metrics = {}
        for result in self.results:
            for operator, data in result['outputs'].items():
                if operator not in operator_metrics:
                    operator_metrics[operator] = []
                operator_metrics[operator].append(data['metrics'])
        
        # Calculate averages
        for operator, metrics_list in operator_metrics.items():
            print(f"\n{operator.upper()}:")
            print("-" * 40)
            
            # Average each metric
            if metrics_list and metrics_list[0]:
                avg_metrics = {}
                for metric in metrics_list[0].keys():
                    values = [m[metric] for m in metrics_list if metric in m]
                    avg_metrics[metric] = sum(values) / len(values) if values else 0
                
                for metric, value in avg_metrics.items():
                    print(f"  {metric}: {value:.3f}")
            else:
                print("  No metrics available")
        
        print("\n" + "="*80)


def run_mvp_experiment():
    """Run the complete MVP experiment."""
    
    # Get API key
    # Load environment variables from .env file
    load_dotenv()
    
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        print("Error: ANTHROPIC_API_KEY not found.")
        print("Set it in .env file: ANTHROPIC_API_KEY='your-key-here'")
        return
    
    # Initialize runner
    runner = ExperimentRunner(api_key)
    
    # Define test prompts - UNSOLVED PROBLEMS across domains
    test_prompts = [
        {
            'id': 'consciousness_hardproblem',
            'prompt': 'What computational architecture could bridge the explanatory gap between neural processes and subjective experience?'
        },
        {
            'id': 'physics_darkmatter',
            'prompt': 'What if dark matter is not a particle but a topological property of spacetime? Design experiments to test this.'
        },
        {
            'id': 'biology_aging',
            'prompt': 'How might we reverse aging by reprogramming epigenetic clocks without triggering cancer?'
        },
        {
            'id': 'math_pvsnp',
            'prompt': 'What if P=NP but the polynomial exponent is so large it makes no practical difference? Explore implications for cryptography and verification.'
        },
        {
            'id': 'climate_geoengineering',
            'prompt': 'Design a reversible climate intervention that modulates cloud albedo without triggering catastrophic precipitation changes.'
        },
        {
            'id': 'society_alignment',
            'prompt': 'How do we create AI systems that remain aligned with human values as both the AI and human values evolve over decades?'
        },
        {
            'id': 'energy_fusion',
            'prompt': 'What alternative approaches to fusion energy could bypass plasma confinement challenges entirely?'
        },
        {
            'id': 'neuroscience_memory',
            'prompt': 'How can we selectively edit traumatic memories while preserving identity and other episodic memories?'
        }
    ]
    
    # Run experiments with problem-focused operators
    print("\n" + "="*80)
    print("PSYCHEDELIC LLM MVP - UNSOLVED PROBLEMS MODE")
    print("="*80)
    print(f"Testing {len(test_prompts)} hard problems with creative operators\n")
    print("Operators: baseline, problem_focused, creative_synthesis, rapid_association\n")
    
    for i, test_prompt in enumerate(test_prompts, 1):
        print(f"\n[{i}/{len(test_prompts)}] Processing: {test_prompt['id']}")
        print(f"Prompt: {test_prompt['prompt'][:80]}...")
        
        # Run problem-focused operators
        runner.run_comparison(
            prompt=test_prompt['prompt'],
            prompt_id=test_prompt['id'],
            operators=['baseline', 'problem_focused', 'creative_synthesis', 'rapid_association']
        )
    
    # Save and summarize results
    runner.save_results('psychedelic_llm_results.csv')
    runner.print_summary()
    
    # Generate recommendations
    print("\n" + "="*80)
    print("RECOMMENDATIONS")
    print("="*80)
    print("""
Based on metrics and analysis:

OPERATOR COMPARISON:
- baseline: Structured, conservative, high coherence
- problem_focused: Creative synthesis + ego dissolution (RECOMMENDED for hard problems)
- creative_synthesis: Cross-domain thinking with 5 reframing strategies
- rapid_association: Maximum divergence, may lose coherence

KEY METRICS:
1. COHERENCE: Must stay True for actionable solutions
2. LEXICAL DIVERSITY: Higher = more semantic exploration
3. METAPHOR DENSITY: Should increase moderately (not decrease!)
4. WORD COUNT: Problem-focused should be 300-600 words (focused creativity)

CRITICAL FIXES IN THIS VERSION:
✓ Added preserve_problem=True to prevent context drift
✓ New creative_synthesis operator with 5 reframing strategies
✓ New problem_focused_transform (lighter pipeline, stays grounded)
✓ Updated prompts to real unsolved problems across 8 domains

NEXT STEPS:
1. Review CSV for solution quality and actionability
2. Compare problem_focused vs baseline for novelty
3. Extract most promising ideas for further development
4. Test on YOUR specific research domain
""")
    
    print("\n✓ MVP experiment complete!")
    print(f"✓ Results saved to: psychedelic_llm_results.csv")
    print(f"✓ Compare operators to identify best for creative problem-solving")
    print(f"✓ Total runs: {len(runner.results)}")


if __name__ == "__main__":
    run_mvp_experiment()
