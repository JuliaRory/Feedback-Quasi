from pathlib import Path
import argparse
import pandas as pd

from src.analysis.erp import compute_erp
from src.analysis.stats import run_statistics

def main(dataset):
    project_root = Path(__file__).resolve().parents[1]

    processed_dir = project_root / "data" / "processed" / dataset
    results_dir = project_root / "results" / dataset
    metadata_dir = project_root / "metadata" / dataset

    conditions = pd.read_csv(
        metadata_dir / "conditions.tsv", sep="\t"
    )
    exclusions = pd.read_csv(
        metadata_dir / "exclusions.tsv", sep="\t"
    )

    erp = compute_erp(processed_dir, conditions, exclusions)
    stats = run_statistics(erp)

    results_dir.mkdir(parents=True, exist_ok=True)
    stats.to_csv(results_dir / "stats.tsv", sep="\t")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", required=True)
    args = parser.parse_args()

    main(args.dataset)