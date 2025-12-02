from faq import get_faq_response
from analyzer import run_resume_analyzer

print("\n🌟 Welcome to RoleFit Chatbot! Ask me anything about RoleFit.\n (Type analyze to start analyzing your resume)\n")

while True:
    user = input("You: ").lower().strip()

    if user in ["exit", "quit", "bye"]:
        print("RoleFit: Goodbye! All the best for your career! 🌟")
        break

    # Resume analyzer trigger
    if "analyze" in user or "resume" in user or "improve" in user:
        print("\nRoleFit: Do you want me to analyze and improve your resume? (yes/no)")
        ans = input("> ").lower().strip()

        if ans == "yes":
            run_resume_analyzer()
            break
        else:
            print("RoleFit: Alright! Ask me anything else. \n")
            continue

    # FAQ response
    response = get_faq_response(user)

    if response:
        print("RoleFit:", response)
    else:
        print("RoleFit: Sorry, I don’t have an answer for that. Try asking about roles, courses, resume, or interview.\n")
