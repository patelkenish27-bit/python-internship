
questions = [
    {
        "question": "1. Which language is used for AI?",
        "options": ["A. HTML", "B. Python", "C. CSS", "D. SQL"],
        "answer": "B"
    },
    {
        "question": "2. Which function displays output in Python?",
        "options": ["A. input()", "B. print()", "C. display()", "D. show()"],
        "answer": "B"
    },
    {
        "question": "3. Which database is used with SQL?",
        "options": ["A. MySQL", "B. HTML", "C. CSS", "D. Python"],
        "answer": "A"
    },
    {
        "question": "4. What is the extension of Python files?",
        "options": [ "A. .html", "B. .java", "C. .py", "D. .css"],
        "answer": "C"
    },
    {
        "question": "5. Which keyword is used to create a function?",
        "options": ["A. function", "B. def", "C. create", "D. fun"],
        "answer": "B"
    }
]

score = 0

print("\n===== WELCOME TO QUIZ GAME =====")

for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    ans = input("Enter your answer (A/B/C/D): ").upper()

    if ans == q["answer"]:
        print("Correct Answer!")
        score += 1
    else:
        print("Wrong Answer!")
        print("Correct answer:", q["answer"])

print("\n===== QUIZ RESULT =====")
print("Total Questions:", len(questions))
print("Correct Answers:", score)
print("Wrong Answers:", len(questions) - score)
print("Your Score:", score, "/", len(questions))

percentage = (score / len(questions)) * 100
print("Percentage:", percentage, "%")

if percentage >= 80:
    print("Excellent Performance!")
elif percentage >= 50:
    print("Good Performance!")
else:
    print("Keep Practicing!")
