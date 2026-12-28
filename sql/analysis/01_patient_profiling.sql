-- 1. Record count and uniqueness
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT patient_id) AS unique_patients,
    COUNT(*) - COUNT(DISTINCT patient_id) AS duplicate_count
FROM patients;

-- 2. Data completeness

SELECT
    COUNT(*) AS total_patients,

    COUNT(gender) AS available_gender,

    COUNT(birth_date) AS available_birth_date,

    ROUND(
        100.0 * COUNT(gender) / NULLIF(COUNT(*), 0),
        2
    ) AS gender_completeness_pct,

    ROUND(
        100.0 * COUNT(birth_date) / NULLIF(COUNT(*), 0),
        2
    ) AS birth_date_completeness_pct

FROM patients;

-- 3. Gender distribution

SELECT
    gender,
    COUNT(*) AS patient_count
FROM patients
GROUP BY gender
ORDER BY patient_count DESC;

-- 4. Birth date validation

SELECT
    MIN(birth_date) AS earliest_birth_date,
    MAX(birth_date) AS latest_birth_date,

    COUNT(*) FILTER (
        WHERE birth_date > CURRENT_DATE
    ) AS future_birth_dates,

    COUNT(*) FILTER (
        WHERE birth_date < CURRENT_DATE - INTERVAL '120 years'
    ) AS unusually_old_birth_dates

FROM patients;


-- 5. Age statistics

SELECT
    MIN(EXTRACT(YEAR FROM AGE(birth_date))) AS min_age,

    MAX(EXTRACT(YEAR FROM AGE(birth_date))) AS max_age,

    ROUND(
        AVG(EXTRACT(YEAR FROM AGE(birth_date))),
        2
    ) AS average_age

FROM patients
WHERE birth_date IS NOT NULL
    AND birth_date <= CURRENT_DATE;