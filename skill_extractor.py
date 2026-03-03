from skills import SKILL_DB

def extract_skills(cleaned_text):
    detected = []

    for skill in SKILL_DB:
        if skill in cleaned_text:
            detected.append(skill)

    return list(set(detected))