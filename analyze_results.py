#!/usr/bin/env python3
"""
Results Analyzer for Psychedelic LLM Experiments
Analyzes CSV output and provides statistical summaries and recommendations.
"""

import csv
import statistics
from collections import defaultdict
from typing import Dict, List

class ResultsAnalyzer:
    """Analyze experimental results from CSV."""
    
    def __init__(self, csv_file: str):
        self.csv_file = csv_file
        self.data = self._load_data()
        
    def _load_data(self) -> List[Dict]:
        """Load CSV data."""
        with open(self.csv_file, 'r', encoding='utf-8') as f:
            return list(csv.DictReader(f))
    
    def analyze_by_operator(self) -> Dict:
        """Calculate statistics grouped by operator."""
        operator_data = defaultdict(lambda: defaultdict(list))
        
        for row in self.data:
            operator = row['operator']
            
            # Collect metrics
            for key, value in row.items():
                if key.startswith('metric_'):
                    metric_name = key.replace('metric_', '')
                    try:
                        operator_data[operator][metric_name].append(float(value))
                    except (ValueError, TypeError):
                        pass
            
            # Collect coherence
            if row['coherent'].lower() == 'true':
                operator_data[operator]['coherence'].append(1)
            else:
                operator_data[operator]['coherence'].append(0)
        
        # Calculate statistics
        stats = {}
        for operator, metrics in operator_data.items():
            stats[operator] = {}
            for metric, values in metrics.items():
                if values:
                    stats[operator][metric] = {
                        'mean': statistics.mean(values),
                        'stdev': statistics.stdev(values) if len(values) > 1 else 0,
                        'min': min(values),
                        'max': max(values),
                        'count': len(values)
                    }
        
        return stats
    
    def compare_to_baseline(self, stats: Dict) -> Dict:
        """Compare each operator to baseline."""
        if 'baseline' not in stats:
            return {}
        
        baseline = stats['baseline']
        comparisons = {}
        
        for operator, metrics in stats.items():
            if operator == 'baseline':
                continue
            
            comparisons[operator] = {}
            for metric, values in metrics.items():
                if metric in baseline:
                    diff = values['mean'] - baseline[metric]['mean']
                    pct_change = (diff / baseline[metric]['mean'] * 100) if baseline[metric]['mean'] != 0 else 0
                    
                    comparisons[operator][metric] = {
                        'diff': diff,
                        'pct_change': pct_change,
                        'direction': 'increase' if diff > 0 else 'decrease' if diff < 0 else 'no change'
                    }
        
        return comparisons
    
    def print_report(self):
        """Print comprehensive analysis report."""
        print("\n" + "="*80)
        print("PSYCHEDELIC LLM EXPERIMENT ANALYSIS")
        print("="*80)
        print(f"Data file: {self.csv_file}")
        print(f"Total runs: {len(self.data)}")
        
        # Get statistics
        stats = self.analyze_by_operator()
        comparisons = self.compare_to_baseline(stats)
        
        # Print operator statistics
        print("\n" + "-"*80)
        print("OPERATOR STATISTICS (Mean ± StdDev)")
        print("-"*80)
        
        for operator, metrics in stats.items():
            print(f"\n{operator.upper()}:")
            for metric, values in sorted(metrics.items()):
                print(f"  {metric:25s}: {values['mean']:7.3f} ± {values['stdev']:6.3f}  "
                      f"[{values['min']:6.3f} to {values['max']:6.3f}]")
        
        # Print comparisons to baseline
        if comparisons:
            print("\n" + "-"*80)
            print("CHANGES FROM BASELINE")
            print("-"*80)
            
            for operator, metrics in comparisons.items():
                print(f"\n{operator.upper()} vs BASELINE:")
                for metric, values in sorted(metrics.items()):
                    symbol = "↑" if values['direction'] == 'increase' else "↓" if values['direction'] == 'decrease' else "→"
                    print(f"  {metric:25s}: {values['pct_change']:+7.1f}% {symbol}  "
                          f"(Δ = {values['diff']:+.3f})")
        
        # Generate recommendations
        self._print_recommendations(comparisons, stats)
    
    def _print_recommendations(self, comparisons: Dict, stats: Dict):
        """Generate and print recommendations."""
        print("\n" + "="*80)
        print("RECOMMENDATIONS")
        print("="*80)
        
        if not comparisons:
            print("\nNo baseline found for comparison.")
            return
        
        # Find best operators for each goal
        print("\n1. BEST OPERATORS BY GOAL:")
        print("-"*40)
        
        # Ego dissolution (lowest first_person_count)
        ego_scores = [(op, comp['first_person_count']['diff']) 
                      for op, comp in comparisons.items() 
                      if 'first_person_count' in comp]
        if ego_scores:
            best_ego = min(ego_scores, key=lambda x: x[1])
            print(f"  Ego Dissolution:      {best_ego[0]} (↓{abs(best_ego[1]):.1f} pronouns)")
        
        # Metaphorical thinking (highest metaphor_density)
        metaphor_scores = [(op, comp['metaphor_density']['diff'])
                          for op, comp in comparisons.items()
                          if 'metaphor_density' in comp]
        if metaphor_scores:
            best_metaphor = max(metaphor_scores, key=lambda x: x[1])
            print(f"  Metaphorical Thinking: {best_metaphor[0]} (↑{best_metaphor[1]:.2f} density)")
        
        # Lexical diversity (highest lexical_diversity)
        diversity_scores = [(op, comp['lexical_diversity']['diff'])
                           for op, comp in comparisons.items()
                           if 'lexical_diversity' in comp]
        if diversity_scores:
            best_diversity = max(diversity_scores, key=lambda x: x[1])
            print(f"  Lexical Diversity:     {best_diversity[0]} (↑{best_diversity[1]:.3f} TTR)")
        
        # Coherence (highest coherence rate)
        coherence_scores = [(op, stats[op]['coherence']['mean'])
                           for op in stats.keys()
                           if 'coherence' in stats[op] and op != 'baseline']
        if coherence_scores:
            best_coherence = max(coherence_scores, key=lambda x: x[1])
            print(f"  Coherence:             {best_coherence[0]} ({best_coherence[1]*100:.0f}% coherent)")
        
        # Flag issues
        print("\n2. WARNINGS & ISSUES:")
        print("-"*40)
        
        warnings = []
        for operator, metrics in stats.items():
            if 'coherence' in metrics and metrics['coherence']['mean'] < 0.7:
                warnings.append(f"  ⚠ {operator}: Low coherence ({metrics['coherence']['mean']*100:.0f}%)")
        
        if warnings:
            for warning in warnings:
                print(warning)
        else:
            print("  ✓ No significant issues detected")
        
        # Suggest next steps
        print("\n3. SUGGESTED NEXT STEPS:")
        print("-"*40)
        print("""
  1. Qualitative Review:
     - Read outputs in CSV to assess creativity and usefulness
     - Look for novel insights and associative leaps
     - Evaluate phenomenological "psychedelic-like" quality
     
  2. Parameter Tuning:
     - If coherence is low: reduce entropy_scale in config.ini
     - If metaphors are low: increase metaphor_temperature
     - If ego not dissolving: strengthen ego_dissolution prompt
     
  3. Human Evaluation:
     - A/B test with blind raters
     - Ask: "Which response is more creative?"
     - Rate on 5-point "psychedelic-like" scale
     
  4. Domain Testing:
     - Test on your specific research problems
     - Compare performance on creativity benchmarks
     - Evaluate utility for your use case
""")
        
        print("\n" + "="*80)
    
    def export_comparison_table(self, output_file: str = 'operator_comparison.csv'):
        """Export operator comparison table."""
        stats = self.analyze_by_operator()
        comparisons = self.compare_to_baseline(stats)
        
        # Build comparison table
        rows = []
        for operator, metrics in stats.items():
            row = {'operator': operator}
            
            # Add mean values
            for metric, values in metrics.items():
                row[f'{metric}_mean'] = values['mean']
                row[f'{metric}_stdev'] = values['stdev']
            
            # Add comparisons if available
            if operator in comparisons:
                for metric, values in comparisons[operator].items():
                    row[f'{metric}_vs_baseline'] = values['pct_change']
            
            rows.append(row)
        
        # Write to CSV
        if rows:
            fieldnames = rows[0].keys()
            with open(output_file, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(rows)
            
            print(f"\n✓ Comparison table exported to: {output_file}")


def main():
    import sys
    
    if len(sys.argv) < 2:
        csv_file = 'psychedelic_llm_results.csv'
        print(f"Using default file: {csv_file}")
        print("(To analyze a different file, run: python analyze_results.py <filename.csv>)")
    else:
        csv_file = sys.argv[1]
    
    try:
        analyzer = ResultsAnalyzer(csv_file)
        analyzer.print_report()
        analyzer.export_comparison_table()
    except FileNotFoundError:
        print(f"\nError: File '{csv_file}' not found.")
        print("Run the experiment first: python psychedelic_llm_mvp.py")
    except Exception as e:
        print(f"\nError analyzing results: {str(e)}")


if __name__ == "__main__":
    main()
