from extraction import extract_clean_text
from preprocessing import preprocess_text
from NLP import process_text
from skill_extractor import extract_skills

if __name__ == "__main__":

    file_path = "Resume.pdf"
    raw_text = extract_clean_text(file_path)
    clean_text = preprocess_text(raw_text)
    tokens = process_text(clean_text)
    skills = extract_skills(clean_text)
    print("Final Tokens:\n")
    print(tokens)
    print("\n--- DETECTED SKILLS ---\n")
    for skill in skills:
        print(skill)