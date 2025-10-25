#!/usr/bin/env python3
"""
Quick Example: Psychedelic LLM Transformation
Demonstrates a single prompt through all operators for rapid evaluation.
Saves results using OutputManager for storage and analysis.
"""

import os
from psychedelic_llm_mvp import PsychedelicLLM, MetricsEvaluator
from output_manager import OutputManager, print_comparison_summary
from dotenv import load_dotenv
import os

load_dotenv()  # Loads .env file
api_key = os.getenv('ANTHROPIC_API_KEY')
def print_comparison(prompt: str, baseline: str, transformed: str, 
                    baseline_metrics: dict, transformed_metrics: dict):
    """Pretty print comparison."""
    print("\n" + "="*80)
    print(f"PROMPT: {prompt}")
    print("="*80)
    
    print("\n" + "-"*80)
    print("BASELINE RESPONSE:")
    print("-"*80)
    print(baseline)
    print("\nMetrics:")
    for k, v in baseline_metrics.items():
        print(f"  {k}: {v:.3f}")
    
    print("\n" + "-"*80)
    print("PSYCHEDELIC-TRANSFORMED RESPONSE:")
    print("-"*80)
    print(transformed)
    print("\nMetrics:")
    for k, v in transformed_metrics.items():
        print(f"  {k}: {v:.3f}")
    
    print("\n" + "-"*80)
    print("METRIC CHANGES (Transformed - Baseline):")
    print("-"*80)
    for k in baseline_metrics.keys():
        diff = transformed_metrics[k] - baseline_metrics[k]
        symbol = "↑" if diff > 0 else "↓" if diff < 0 else "→"
        print(f"  {k}: {diff:+.3f} {symbol}")
    
    print("\n" + "="*80)


def main():
    # Get API key
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        print("Error: Set ANTHROPIC_API_KEY environment variable")
        print("Example: export ANTHROPIC_API_KEY='your-key-here'")
        return
    
    # Initialize
    llm = PsychedelicLLM(api_key)
    evaluator = MetricsEvaluator()
    manager = OutputManager(results_dir="results")
    
    # Test prompt (you can change this!)
    prompt = "What new forms of consciousness might emerge in future AI systems?"
    
    print("\n🧪 QUICK PSYCHEDELIC LLM TEST")
    print("Testing single prompt with baseline vs full transformation\n")
    
    # Generate responses
    print("Generating baseline response...")
    baseline = llm.baseline_response(prompt)
    baseline_metrics = evaluator.evaluate_all(baseline)
    
    print("Generating psychedelic-transformed response...")
    transformed = llm.full_psychedelic_transform(prompt)
    transformed_metrics = evaluator.evaluate_all(transformed)
    
    # Print comparison
    print_comparison(prompt, baseline, transformed, baseline_metrics, transformed_metrics)
    
    # Save results using OutputManager
    print("\n💾 Saving results...")
    saved_files = manager.save_comparison(
        prompt=prompt,
        baseline_text=baseline,
        baseline_metrics=baseline_metrics,
        transformed_text=transformed,
        transformed_metrics=transformed_metrics,
        output_format="both"
    )
    
    print(f"✓ Results saved:")
    for file_type, file_path in saved_files.items():
        print(f"  - {file_type}: {file_path}")
    
    print("\n📊 Result Summary:")
    print(f"  Results directory: {manager.results_dir}")
    results = manager.list_results(limit=3)
    if results:
        for date, timestamps in results.items():
            print(f"  {date}: {len(timestamps)} run(s)")
    
    print("\n✓ Test complete!")
    print("\nTo run full experiment with multiple prompts, run:")
    print("  python psychedelic_llm_mvp.py")
    print("\nTo view saved results:")
    print("  - Check the 'results' directory for timestamped JSON/CSV files")
    print("  - Or load with: OutputManager().load_comparison('results/YYYY-MM-DD/HH-MM-SS')")


if __name__ == "__main__":
    main()
