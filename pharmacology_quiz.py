# pharmacology_quiz.py
# Simple 3-question pharmacology quiz for students

def ask_question(question, options, correct_answer, explanation):
    print("\n" + question)
    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")

    while True:
        try:
            answer = int(input("\nEnter the number of your answer: "))
            if 1 <= answer <= len(options):
                if options[answer - 1].lower() == correct_answer.lower():
                    print("✅ Correct!")
                    print("💡 " + explanation)
                    return True
                else:
                    print(f"❌ Incorrect. The correct answer was '{correct_answer}'.")
                    print("💡 " + explanation)
                    return False
            else:
                print("⚠️ Please choose a valid option number.")
        except ValueError:
            print("⚠️ Please enter a number.")

def main():
    print("=== Pharmacology Quiz ===")
    print("Welcome! Test your basic pharmacology knowledge.")
    print("----------------------------------------------")

    questions = [
        {
            "question": "1️⃣ A 15-year-old has a mild headache. What is the best first-line treatment?",
            "options": ["Paracetamol", "Morphine", "Aspirin", "Ibuprofen"],
            "correct": "Paracetamol",
            "explanation": "Paracetamol is safe and effective for mild pain and fever."
        },
        {
            "question": "2️⃣ Which of the following is an antibiotic?",
            "options": ["Amoxicillin", "Metformin", "Salbutamol", "Ibuprofen"],
            "correct": "Amoxicillin",
            "explanation": "Amoxicillin is a penicillin-type antibiotic used to treat bacterial infections."
        },
        {
            "question": "3️⃣ Which drug is used to treat asthma attacks?",
            "options": ["Aspirin", "Salbutamol", "Insulin", "Amoxicillin"],
            "correct": "Salbutamol",
            "explanation": "Salbutamol is a bronchodilator that relaxes airway muscles during asthma attacks."
        }
    ]

    score = 0

    for q in questions:
        if ask_question(q["question"], q["options"], q["correct"], q["explanation"]):
            score += 1

    print("\n----------------------------------------------")
    print(f"🏁 You scored {score} out of {len(questions)}!")
    if score == 3:
        print("🌟 Excellent! You’re a future pharmacologist!")
    elif score == 2:
        print("👍 Good job! A little revision and you'll ace it.")
    else:
        print("💪 Keep studying! You’ll get there.")

if __name__ == "__main__":
    main()
