from datetime import date


def transform_patient(patient):

    patient_id = patient.get("id")

    if not patient_id:
        raise ValueError("Patient ID is missing")

    gender = patient.get("gender")

    birth_date = patient.get("birthDate")

    if birth_date and len(birth_date) == 10:
        birth_date = date.fromisoformat(birth_date)
    else:
        birth_date = None

    return {
        "patient_id": patient_id,
        "gender": gender,
        "birth_date": birth_date
    }