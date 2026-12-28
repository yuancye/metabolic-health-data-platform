
CREATE TABLE IF NOT EXISTS patients (
    patient_id TEXT PRIMARY KEY,
    gender TEXT,
    birth_date DATE,
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS observations (
    observation_id TEXT PRIMARY KEY,
    patient_id TEXT REFERENCES patients(patient_id),
    loinc_code TEXT,
    observation_name TEXT,
    value_numeric NUMERIC,
    unit TEXT,
    effective_datetime TIMESTAMPTZ,
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_observations_patient_time
ON observations (patient_id, effective_datetime);
