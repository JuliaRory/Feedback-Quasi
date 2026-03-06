def run_preprocessing_pipeline(
    raw_dir,
    output_dir,
    acquisition_params,
    preprocessing_params,
):
    for subject in raw_dir.iterdir():
        preprocess_subject(
            subject,
            output_dir / subject.name,
            acquisition_params,
            preprocessing_params,
        )