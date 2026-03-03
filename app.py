from extraction import extract_clean_text
from preprocessing import preprocess_text
from NLP import process_text
from skill_extractor import extract_skills
from similarity import calculate_similarity   # NEW IMPORT


if __name__ == "__main__":

    file_path = "Resume.pdf"

    # Step 1: Extract
    raw_text = extract_clean_text(file_path)

    # Step 2: Clean
    clean_text = preprocess_text(raw_text)

    # Step 3: NLP Tokens
    tokens = process_text(clean_text)

    # Step 4: Skill Detection
    skills = extract_skills(clean_text)

    # Step 5: Job Description Input
    print("\nPaste Job Description Below:\n")
    jd_text = input()

    # Step 6: Calculate Similarity
    score = calculate_similarity(clean_text, jd_text)

    # Output Section
    print("\n--- FINAL TOKENS ---\n")
    print(tokens)

    print("\n--- DETECTED SKILLS ---\n")
    for skill in skills:
        print(skill)

    print(f"\n🎯 Resume Match Score: {score}%")