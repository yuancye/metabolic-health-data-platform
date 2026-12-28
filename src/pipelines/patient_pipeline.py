import argparse

from src.ingestion.fhir_client import fetch_patients
from src.transformation.patient_transformer import transform_patient
from src.loading.patient_loader import load_patients


def run_patient_pipeline(page_size=100, max_pages=None):

    # Extract
    patients = fetch_patients(
        page_size=page_size,
        max_pages=max_pages
    )

    print(f"Extracted {len(patients)} patients")

    # Transform
    transformed_patients = [
        transform_patient(patient)
        for patient in patients
    ]

    print(f"Transformed {len(transformed_patients)} patients")

    # Load
    load_patients(transformed_patients)


def parse_args():

    parser = argparse.ArgumentParser(
        description="Extract FHIR patients and load them into PostgreSQL"
    )

    parser.add_argument(
        "--page_size",
        type=int,
        default=100,
        help="Number of patients requested per page"
    )

    parser.add_argument(
        "--max-pages",
        type=int,
        default=None,
        help="Maximum number of pages to fetch"
    )

    return parser.parse_args()


if __name__ == "__main__":

    args = parse_args()

    if args.page_size <= 0:
        raise SystemExit("--page_size must be greater than 0")

    if args.max_pages is not None and args.max_pages <= 0:
        raise SystemExit("--max-pages must be greater than 0")

    run_patient_pipeline(
        page_size=args.page_size,
        max_pages=args.max_pages
    )