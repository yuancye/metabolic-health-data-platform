from src.database.connection import get_connection


def load_patients(patients):

    sql = """
        INSERT INTO patients (
            patient_id,
            gender,
            birth_date
        )
        VALUES (
            %(patient_id)s,
            %(gender)s,
            %(birth_date)s
        )
        ON CONFLICT (patient_id)
        DO UPDATE SET 
            gender = EXCLUDED.gender,
            birth_date = EXCLUDED.birth_date,
            updated_at = NOW();
    """

    # Idempotency（幂等性）UPDATE SET update and insert

    with get_connection() as conn:

        with conn.cursor() as cur:

            cur.executemany(sql, patients)

    print(f"Loaded {len(patients)} patient records")