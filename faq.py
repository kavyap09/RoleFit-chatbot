# FAQ data
faqs = {
    "what is rolefit": 
        "RoleFit is an intelligent web application that analyzes your resume against a selected job description and provides skill gaps, matching percentage, and a personalized roadmap.",

    "how does rolefit work": 
        "RoleFit compares your resume with a chosen job description and shows matching skills, missing skills, and a readiness percentage.",

    "roles": 
        "RoleFit supports job roles like Web Developer, Data Analyst, UI/UX Designer, Software Engineer, Cloud Engineer, and Cybersecurity Analyst.",

    "courses": 
        "RoleFit suggests online courses that match the skills needed for your target job role.",

    "resume analysis": 
        "Yes! RoleFit can analyze your resume and give a detailed score, missing skills, and improvements.",

    "interview": 
        "RoleFit helps with HR questions, technical questions, and interview tips based on your chosen job role."
}


# KEYWORD MAPPING (smart matching)
keyword_map = {
    "what": "what is rolefit",
    "rolefit": "what is rolefit",
    "how": "how does rolefit work",
    "work": "how does rolefit work",
    "roles": "roles",
    "job": "roles",
    "jobs": "roles",
    "course": "courses",
    "courses": "courses",
    "learn": "courses",
    "resume": "resume analysis",
    "cv": "resume analysis",
    "improve": "resume analysis",
    "analysis": "resume analysis",
    "interview": "interview",
    "prepare": "interview",
    "questions": "interview"
}



def get_faq_response(user_text):
    user_text = user_text.lower()

    # 1️⃣ Check exact phrase
    for question in faqs:
        if question in user_text:
            return faqs[question]

    # 2️⃣ Check keyword-based mapping
    for key in keyword_map:
        if key in user_text:
            mapped_question = keyword_map[key]
            return faqs[mapped_question]

    return None
