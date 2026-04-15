# formatter.py

def format_case(case):
    """
    Convert a single TCGA case into a RAG-friendly text document.
    """

    diagnoses = case.get("diagnoses", [])
    demographic = case.get("demographic", {})
    exposures = case.get("exposures", [])
    samples = case.get("samples", [])

    d = diagnoses[0] if diagnoses else {}
    e = exposures[0] if exposures else {}
    s = samples[0] if samples else {}

    age = convert_age(d.get('age_at_diagnosis'))

    doc = f"""
Patient Summary:
Patient ID: {case.get('case_id')}
Cancer Type: {case.get('disease_type')}
Primary Site: {case.get('primary_site')}

Diagnosis:
- {d.get('primary_diagnosis')}
- Stage: {d.get('tumor_stage')}
- Age: {age}
- Status: {d.get('vital_status')}

Demographics:
- Gender: {demographic.get('gender')}
- Race: {demographic.get('race')}
- Ethnicity: {demographic.get('ethnicity')}

Risk Factors:
- Smoking: {e.get('tobacco_smoking_status')}
- Alcohol: {e.get('alcohol_history')}

Sample:
- Type: {s.get('sample_type')}
- Tissue: {s.get('tissue_type')}
"""

    return doc.strip()

def convert_age(days):
    if not days:
        return "Unknown"
    return f"{round(days / 365.25, 1)} years"