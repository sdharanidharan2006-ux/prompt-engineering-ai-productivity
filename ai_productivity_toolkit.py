"""
AI Productivity Toolkit
A beginner-friendly prompt engineering toolkit for common productivity tasks.

Note:
This project creates reusable prompts. It does not call an external AI model/API.
Copy the generated prompts into an AI assistant to receive AI-generated results.
"""

import json


def create_summary_prompt(text):
    """Create a prompt to summarize supplied text."""
    return (
        "Act as a clear and accurate summarization assistant. "
        "Summarize the text below in 5 concise bullet points. "
        "Do not add information that is not present in the text.\n\n"
        f"TEXT:\n{text}"
    )


def create_email_prompt(topic, recipient, tone="professional"):
    """Create a prompt for drafting an email."""
    return (
        f"Act as a professional email-writing assistant. Write an email to {recipient}. "
        f"Use a {tone} tone. Keep it clear, polite, and concise.\n\n"
        f"EMAIL PURPOSE: {topic}\n"
        "Do not invent dates, promises, or personal details. Use placeholders where needed."
    )


def create_resume_prompt(role, skills, experience):
    """Create a prompt for improving resume content."""
    return (
        "Act as an ATS-friendly resume assistant. Suggest a concise resume summary "
        "and relevant bullet points. Do not invent qualifications or achievements.\n\n"
        f"TARGET ROLE: {role}\n"
        f"SKILLS: {skills}\n"
        f"EXPERIENCE / PROJECTS: {experience}"
    )


def create_code_debug_prompt(code, error):
    """Create a prompt to help explain and debug code."""
    return (
        "Act as a beginner-friendly programming tutor. Review the code and error below. "
        "Explain the cause, show a corrected version, and describe the changes step by step. "
        "Do not assume missing project details.\n\n"
        f"CODE:\n{code}\n\nERROR MESSAGE:\n{error}"
    )


def create_classification_prompt(text, categories):
    """Create a prompt to classify text into one of the supplied categories."""
    return (
        "Classify the text into exactly one of the categories below. "
        "Return JSON with keys category and reason. "
        "Use only the provided categories.\n\n"
        f"CATEGORIES: {', '.join(categories)}\n"
        f"TEXT: {text}\n\n"
        'OUTPUT FORMAT: {"category": "chosen category", "reason": "short explanation"}'
    )


def demonstrate_json_output():
    """Show how structured JSON output can be represented and validated."""
    sample = {
        "task": "summarization",
        "status": "example",
        "points": [
            "Identify the main idea",
            "Keep only important details",
            "Use clear and concise language"
        ]
    }
    return json.dumps(sample, indent=4)


def main():
    print("=" * 55)
    print("       AI PRODUCTIVITY TOOLKIT")
    print("=" * 55)
    print("1. Create a summarization prompt")
    print("2. Create an email prompt")
    print("3. Create a resume prompt")
    print("4. Create a code debugging prompt")
    print("5. Create a text classification prompt")
    print("6. Show a structured JSON example")
    print("0. Exit")

    while True:
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            text = input("Paste the text to summarize: ")
            print("\nPROMPT:\n", create_summary_prompt(text))
        elif choice == "2":
            topic = input("What is the email about? ")
            recipient = input("Who will receive it? ")
            tone = input("Tone (professional/friendly/formal): ") or "professional"
            print("\nPROMPT:\n", create_email_prompt(topic, recipient, tone))
        elif choice == "3":
            role = input("Target job role: ")
            skills = input("Your skills: ")
            experience = input("Your projects or experience: ")
            print("\nPROMPT:\n", create_resume_prompt(role, skills, experience))
        elif choice == "4":
            code = input("Paste your code: ")
            error = input("Paste the error message: ")
            print("\nPROMPT:\n", create_code_debug_prompt(code, error))
        elif choice == "5":
            text = input("Enter the text to classify: ")
            categories = input("Enter categories separated by commas: ").split(",")
            categories = [item.strip() for item in categories if item.strip()]
            print("\nPROMPT:\n", create_classification_prompt(text, categories))
        elif choice == "6":
            print("\nJSON EXAMPLE:\n", demonstrate_json_output())
        elif choice == "0":
            print("Thank you for using AI Productivity Toolkit!")
            break
        else:
            print("Invalid choice. Please enter a number from 0 to 6.")


if __name__ == "__main__":
    main()
