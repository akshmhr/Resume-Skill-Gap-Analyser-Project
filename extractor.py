from skills_db import SKILL_DB
from text_utils import clean_text

def extract_skills(resume_text: str) -> list:
    cleaned_text = clean_text(resume_text)
    extracted_skills = set()

    for canonical, variants in SKILL_DB.items():
        for variant in variants:
            variant_clean = clean_text(variant)
            if variant_clean in cleaned_text:
                extracted_skills.add(canonical)
                break

    return sorted(extracted_skills)