import argparse
from pathlib import Path
import json

from src.preprocessing.pipeline import run_preprocessing_pipeline

def load_json(path):
    with open(path) as f:
        return json.load(f)

def main(dataset):
    project_root = Path(__file__).resolve().parents[1]

    raw_dir = project_root / "data" / "raw" / dataset
    interim_dir = project_root / "data" / "interim" / dataset
    metadata_dir = project_root / "metadata" / dataset

    acquisition = load_json(metadata_dir / "acquisition.json")
    preprocessing = load_json(metadata_dir / "preprocessing.json")

    run_preprocessing_pipeline(
        raw_dir=raw_dir,
        output_dir=interim_dir,
        acquisition_params=acquisition,
        preprocessing_params=preprocessing,
    )

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", required=True,
                        choices=["pilot", "experiment"])
    args = parser.parse_args()

    main(args.dataset)