import json

def load_sections():
    with open("sections.json") as f:
        return json.load(f)

skills_keywords = [
    "python", "java", "html", "css", "javascript", "sql",
    "react", "node", "node.js", "mongodb", "express", "mysql", "django", "flask"
]

def run_resume_analyzer():
    sections = load_sections()

    print("\n💬 Paste your resume text below. Type 'done' when finished.\n")

    lines = []
    while True:
        text = input()
        if text.lower().strip() == "done":
            break
        lines.append(text)

    resume = " ".join(lines).lower()
    score = 0

    print("\n-------------------------------------")
    print("      RESUME ANALYSIS REPORT")
    print("-------------------------------------\n")

    # -------------------------------------------------------------
    # 1) SECTION CHECK (HIGHLY ACCURATE)
    # -------------------------------------------------------------
    print("📌 SECTION CHECK:")

    section_found = {}

    for sec, keywords in sections.items():
        if any(k.lower() in resume for k in keywords):
            print(f" ✔ {sec} section found (+6)")
            section_found[sec] = True
            score += 6
        else:
            print(f" ❌ Missing {sec} section")
            section_found[sec] = False

    # penalize missing IMPORTANT sections
    for sec in ["Skills", "Projects", "Experience", "Summary", "Achievements", "Contact"]:
        if not section_found.get(sec, False):
            score -= 3

    print("\n-------------------------------------")

    # -------------------------------------------------------------
    # 2) MENTIONED SKILLS (NO SCORING)
    # -------------------------------------------------------------
    print("📌 MENTIONED SKILLS:")
    found = [s for s in skills_keywords if s in resume]

    if found:
        for s in found:
            print("   •", s.upper())
    else:
        print(" ❌ No technical skills detected")

    print("\n-------------------------------------")

    # -------------------------------------------------------------
    # 3) PROJECT QUALITY (VERY STRICT)
    # -------------------------------------------------------------
    print("📌 PROJECT QUALITY:")

    # find lines under PROJECTS section
    project_block = []
    in_projects = False

    for line in lines:
        if "project" in line.lower():
            in_projects = True
            project_block.append(line)
        elif in_projects and line.strip() == "":
            break
        elif in_projects:
            project_block.append(line)

    if not project_block:
        print(" ❌ No project found (+0)")
    else:
        print(" ✔ Project section detected (+5)")
        score += 5

        full_project_text = " ".join(project_block).lower()

        # Strong description condition:
        if len(full_project_text.split()) > 30:
            print(" ✔ Strong project description (+10)")
            score += 10
        else:
            print(" ⚠️ Weak or short project description (+0)")

        # Suggested bullet
        tech_used = ", ".join([s.upper() for s in skills_keywords if s in full_project_text])
        if tech_used == "":
            tech_used = "relevant technologies"

        print(" 🔧 Suggested Bullet:")
        print(f"    • Developed a project using {tech_used}; implemented key features and improved performance.")

    print("\n-------------------------------------")

    # -------------------------------------------------------------
    # 4) LANGUAGE QUALITY
    # -------------------------------------------------------------
    print("📌 LANGUAGE QUALITY:")

    weak_phrases = [
        "not very strong", "just did", "small project", "simple", "basic",
        "something", "no experience", "weak", "i want job"
    ]

    found_bad = [p for p in weak_phrases if p in resume]

    if found_bad:
        print(" ⚠️ Weak phrases found:", ", ".join(found_bad))
        deduction = len(found_bad) * 3
        print(f" → -{deduction} points")
        score -= deduction
    else:
        print(" ✔ Clean professional language (+5)")
        score += 5

    print("\n-------------------------------------")

    # -------------------------------------------------------------
    # 5) LENGTH & FORMATTING
    # -------------------------------------------------------------
    print("📌 LENGTH & FORMATTING:")

    word_count = len(resume.split())
    if 120 <= word_count <= 350:
        print(" ✔ Good resume length (+5)")
        score += 5
    else:
        print(" ⚠️ Unbalanced length (+0)")

    if len(lines) >= 8:
        print(" ✔ Well formatted (+5)")
        score += 5
    else:
        print(" ⚠️ Poor formatting (+0)")

    print("\n-------------------------------------")

    # -------------------------------------------------------------
    # FINAL SCORE
    # -------------------------------------------------------------
    if score < 0:
        score = 0

    print(f"📌 FINAL SCORE: ⭐ {score}/100")

    if score >= 85:
        print("Grade: Excellent")
    elif score >= 65:
        print("Grade: Good")
    elif score >= 40:
        print("Grade: Average")
    else:
        print("Grade: Needs Improvement")

    print("\n-------------------------------------")
    print("ResumeBot: Analysis completed! 🎉")
