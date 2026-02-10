from resume_parser import parse_resume
from extractor import extract_skills

resume_text = parse_resume("resume.pdf")
skills = extract_skills(resume_text)

print("Extracted Skills:")
for s in skills:
    print("-", s)