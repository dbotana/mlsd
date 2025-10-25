#!/usr/bin/env python3
"""
Output Manager: Store and organize quick_example.py results.
Saves baseline vs transformed comparisons with timestamps, metrics, and metadata.
"""

import json
import csv
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional


class OutputManager:
    """Manages storage and organization of psychedelic LLM experiment results."""
    
    def __init__(self, results_dir: str = "results"):
        """
        Initialize output manager.
        
        Args:
            results_dir: Root directory for storing results (created if missing)
        """
        self.results_dir = Path(results_dir)
        self.results_dir.mkdir(exist_ok=True)
        
    def _get_timestamped_subdir(self) -> Path:
        """Create and return a timestamped subdirectory (YYYY-MM-DD/HH-MM-SS)."""
        now = datetime.now()
        date_dir = self.results_dir / now.strftime("%Y-%m-%d")
        time_dir = date_dir / now.strftime("%H-%M-%S")
        time_dir.mkdir(parents=True, exist_ok=True)
        return time_dir
    
    def save_comparison(self, 
                       prompt: str,
                       baseline_text: str,
                       baseline_metrics: Dict[str, float],
                       transformed_text: str,
                       transformed_metrics: Dict[str, float],
                       output_format: str = "json") -> Dict[str, str]:
        """
        Save a baseline vs transformed comparison.
        
        Args:
            prompt: The original prompt
            baseline_text: Baseline LLM response
            baseline_metrics: Metrics for baseline response
            transformed_text: Psychedelic-transformed response
            transformed_metrics: Metrics for transformed response
            output_format: "json", "csv", or "both"
            
        Returns:
            Dict with keys 'json_file', 'csv_file', 'metadata_file' (paths saved)
        """
        subdir = self._get_timestamped_subdir()
        timestamp = datetime.now().isoformat()
        
        # Prepare comparison data
        comparison = {
            'timestamp': timestamp,
            'prompt': prompt,
            'baseline': {
                'text': baseline_text,
                'metrics': baseline_metrics
            },
            'transformed': {
                'text': transformed_text,
                'metrics': transformed_metrics
            },
            'metric_changes': {
                key: transformed_metrics.get(key, 0) - baseline_metrics.get(key, 0)
                for key in baseline_metrics.keys()
            }
        }
        
        saved_files = {}
        
        # Save as JSON (detailed, preserves full structure)
        if output_format in ("json", "both"):
            json_file = subdir / "comparison.json"
            with open(json_file, 'w', encoding='utf-8') as f:
                json.dump(comparison, f, indent=2, ensure_ascii=False)
            saved_files['json_file'] = str(json_file)
        
        # Save as CSV (flat format for easy analysis)
        if output_format in ("csv", "both"):
            csv_file = subdir / "comparison.csv"
            self._save_comparison_csv(csv_file, comparison)
            saved_files['csv_file'] = str(csv_file)
        
        # Save metadata separately (useful for batch processing)
        metadata_file = subdir / "metadata.json"
        metadata = {
            'timestamp': timestamp,
            'prompt_length': len(prompt),
            'baseline_length': len(baseline_text),
            'transformed_length': len(transformed_text),
            'output_format': output_format
        }
        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2)
        saved_files['metadata_file'] = str(metadata_file)
        
        return saved_files
    
    @staticmethod
    def _save_comparison_csv(filepath: Path, comparison: Dict[str, Any]) -> None:
        """Save comparison data in flattened CSV format."""
        row = {
            'timestamp': comparison['timestamp'],
            'prompt': comparison['prompt'],
            'baseline_text': comparison['baseline']['text'],
            'transformed_text': comparison['transformed']['text'],
        }
        
        # Add baseline metrics with prefix
        for k, v in comparison['baseline']['metrics'].items():
            row[f'baseline_{k}'] = v
        
        # Add transformed metrics with prefix
        for k, v in comparison['transformed']['metrics'].items():
            row[f'transformed_{k}'] = v
        
        # Add metric changes
        for k, v in comparison['metric_changes'].items():
            row[f'delta_{k}'] = v
        
        fieldnames = list(row.keys())
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerow(row)
    
    def list_results(self, limit: Optional[int] = None) -> Dict[str, list]:
        """
        List all saved results organized by date and time.
        
        Args:
            limit: Max number of results to return (None = all)
            
        Returns:
            Dict mapping date → list of timestamped subdirectories
        """
        results_by_date = {}
        
        if not self.results_dir.exists():
            return results_by_date
        
        for date_dir in sorted(self.results_dir.iterdir(), reverse=True):
            if date_dir.is_dir():
                date_key = date_dir.name
                time_dirs = []
                for time_dir in sorted(date_dir.iterdir(), reverse=True):
                    if time_dir.is_dir():
                        time_dirs.append({
                            'timestamp': time_dir.name,
                            'path': str(time_dir),
                            'files': [f.name for f in time_dir.iterdir() if f.is_file()]
                        })
                if time_dirs:
                    results_by_date[date_key] = time_dirs[:limit] if limit else time_dirs
        
        return results_by_date
    
    def load_comparison(self, result_path: str) -> Optional[Dict[str, Any]]:
        """
        Load a saved comparison from its directory.
        Looks for comparison.json first, falls back to CSV.
        
        Args:
            result_path: Path to timestamped result directory
            
        Returns:
            Comparison dict or None if not found
        """
        path = Path(result_path)
        
        # Try JSON first
        json_file = path / "comparison.json"
        if json_file.exists():
            with open(json_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        
        # Try CSV as fallback
        csv_file = path / "comparison.csv"
        if csv_file.exists():
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                row = next(reader, None)
                if row:
                    return row
        
        return None
    
    def export_summary(self, output_file: str = "summary.json") -> str:
        """
        Export summary of all results (useful for batch analysis).
        
        Args:
            output_file: Name of summary file to create
            
        Returns:
            Path to summary file
        """
        summary = {
            'generated_at': datetime.now().isoformat(),
            'total_results': 0,
            'results_by_date': self.list_results()
        }
        
        # Count total results
        for date_results in summary['results_by_date'].values():
            summary['total_results'] += len(date_results)
        
        summary_path = self.results_dir / output_file
        with open(summary_path, 'w', encoding='utf-8') as f:
            json.dump(summary, f, indent=2)
        
        return str(summary_path)


def print_comparison_summary(comparison: Dict[str, Any], verbose: bool = False) -> None:
    """Pretty-print a comparison with optional verbosity."""
    print("\n" + "="*80)
    print(f"PROMPT: {comparison['prompt']}")
    print("="*80)
    
    print("\n" + "-"*80)
    print("BASELINE RESPONSE:")
    print("-"*80)
    if verbose:
        print(comparison['baseline']['text'])
    else:
        text = comparison['baseline']['text']
        print(text[:500] + ("..." if len(text) > 500 else ""))
    
    print("\nBaseline Metrics:")
    for k, v in comparison['baseline']['metrics'].items():
        print(f"  {k}: {v:.3f}")
    
    print("\n" + "-"*80)
    print("PSYCHEDELIC-TRANSFORMED RESPONSE:")
    print("-"*80)
    if verbose:
        print(comparison['transformed']['text'])
    else:
        text = comparison['transformed']['text']
        print(text[:500] + ("..." if len(text) > 500 else ""))
    
    print("\nTransformed Metrics:")
    for k, v in comparison['transformed']['metrics'].items():
        print(f"  {k}: {v:.3f}")
    
    print("\n" + "-"*80)
    print("METRIC CHANGES (Transformed - Baseline):")
    print("-"*80)
    for k, v in comparison['metric_changes'].items():
        symbol = "↑" if v > 0 else "↓" if v < 0 else "→"
        print(f"  {k}: {v:+.3f} {symbol}")
    
    print("\n" + "="*80)


if __name__ == "__main__":
    # Quick test
    manager = OutputManager()
    
    test_comparison = {
        'timestamp': datetime.now().isoformat(),
        'prompt': 'Test prompt',
        'baseline': {
            'text': 'Baseline response',
            'metrics': {'metric_1': 0.5, 'metric_2': 0.8}
        },
        'transformed': {
            'text': 'Transformed response',
            'metrics': {'metric_1': 0.6, 'metric_2': 0.9}
        }
    }
    
    print("Testing OutputManager...")
    files = manager.save_comparison(
        prompt=test_comparison['prompt'],
        baseline_text=test_comparison['baseline']['text'],
        baseline_metrics=test_comparison['baseline']['metrics'],
        transformed_text=test_comparison['transformed']['text'],
        transformed_metrics=test_comparison['transformed']['metrics'],
        output_format="both"
    )
    
    print(f"✓ Files saved: {files}")
    print(f"✓ Results directory: {manager.results_dir}")
    print(f"✓ All results: {manager.list_results()}")
