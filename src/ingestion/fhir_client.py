
import os

import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv(
    "FHIR_BASE_URL",
    "https://server.fire.ly/r4"
).rstrip("/")


def fetch_patients(page_size=100, max_pages=None):

    url = f"{BASE_URL}/Patient"

    query_params = {
        "_count": page_size,
        "_format": "json"
    }

    headers = {
        "Accept": "application/fhir+json"
    }

    patients = []
    page = 0

    while url:

        response = requests.get(
            url,
            params=query_params,
            headers=headers,
            timeout=30
        )

        response.raise_for_status()

        bundle = response.json()

        if bundle.get("resourceType") != "Bundle":
            raise ValueError("Expected a FHIR Bundle")

        page += 1

        for entry in bundle.get("entry", []):
            resource = entry.get("resource", {})

            if resource.get("resourceType") == "Patient":
                patients.append(resource)

        print(
            f"Page {page}: "
            f"Fetched {len(patients)} patients so far"
        )

        if max_pages is not None and page >= max_pages:
            break

        url = get_next_url(bundle)

        query_params = None

    return patients

# pagination

def get_next_url(bundle):
    for link in bundle.get("link", []):
        if link.get("relation") == "next":
            return link.get("url")

    return None

if __name__ == "__main__":

    patients = fetch_patients(
        page_size=100,
        max_pages=3
    )

    print(f"Total patients: {len(patients)}")

    for patient in patients[:5]:
        print(
            patient.get("id"),
            patient.get("gender"),
            patient.get("birthDate")
        )