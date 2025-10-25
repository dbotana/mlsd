#!/usr/bin/env python3
"""
Test Problem-Focused Transform
Quick test of the new problem_focused_transform operator on a hard problem.
"""

import os
from dotenv import load_dotenv
from psychedelic_llm_mvp import PsychedelicLLM, MetricsEvaluator
from output_manager import OutputManager

def main():
    # Load environment
    load_dotenv()
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        print("Error: Set ANTHROPIC_API_KEY in .env file or environment")
        return
    
    # Initialize
    llm = PsychedelicLLM(api_key)
    evaluator = MetricsEvaluator()
    manager = OutputManager(results_dir="results")
    
    # Hard unsolved problem
    prompt = "How can we create AI systems that remain aligned with human values as both the AI and human values evolve over decades?"
    
    print("\n" + "="*80)
    print("TESTING: Problem-Focused Transform")
    print("="*80)
    print(f"\nPrompt: {prompt}\n")
    
    # Generate baseline
    print("🔹 Generating baseline response...")
    baseline = llm.baseline_response(prompt)
    baseline_metrics = evaluator.evaluate_all(baseline)
    
    print(f"  ✓ Baseline: {baseline_metrics['word_count']} words, "
          f"coherent, {baseline_metrics['first_person_count']} first-person")
    
    # Generate problem-focused transform
    print("\n🔹 Generating problem-focused transform...")
    print("  (creative_synthesis + light ego dissolution)")
    transformed = llm.problem_focused_transform(prompt)
    transformed_metrics = evaluator.evaluate_all(transformed)
    
    print(f"  ✓ Transformed: {transformed_metrics['word_count']} words, "
          f"{transformed_metrics['first_person_count']} first-person, "
          f"{transformed_metrics['metaphor_density']:.2f} metaphor density")
    
    # Display results
    print("\n" + "-"*80)
    print("BASELINE RESPONSE:")
    print("-"*80)
    print(baseline)
    
    print("\n" + "-"*80)
    print("PROBLEM-FOCUSED TRANSFORM:")
    print("-"*80)
    print(transformed)
    
    # Metrics comparison
    print("\n" + "-"*80)
    print("METRIC CHANGES:")
    print("-"*80)
    for k in baseline_metrics.keys():
        diff = transformed_metrics[k] - baseline_metrics[k]
        symbol = "↑" if diff > 0 else "↓" if diff < 0 else "→"
        print(f"  {k}: {baseline_metrics[k]:.2f} → {transformed_metrics[k]:.2f} ({diff:+.2f} {symbol})")
    
    # Save results
    print("\n💾 Saving comparison...")
    saved = manager.save_comparison(
        prompt=prompt,
        baseline_text=baseline,
        baseline_metrics=baseline_metrics,
        transformed_text=transformed,
        transformed_metrics=transformed_metrics,
        output_format="both"
    )
    
    print(f"✓ Saved to: {saved.get('json_file', 'N/A')}")
    
    print("\n" + "="*80)
    print("ANALYSIS:")
    print("="*80)
    print("Compare the baseline vs transformed for:")
    print("  • Novelty: Does transformed suggest unconventional approaches?")
    print("  • Actionability: Are ideas concrete enough to pursue?")
    print("  • Relevance: Does it stay grounded in the original problem?")
    print("  • Cross-domain: Does it draw from multiple disciplines?")
    print("\n✓ Test complete!")


if __name__ == "__main__":
    main()
